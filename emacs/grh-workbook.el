;;; grh-workbook.el --- Work through the GRH exercise sheets  -*- lexical-binding: t; -*-

;; Copyright (C) 2026  Paul D. Nelson

;; Author: Paul D. Nelson <ultrono@gmail.com>
;; Maintainer: Paul D. Nelson <ultrono@gmail.com>
;; Version: 0.1
;; URL: https://github.com/ultronozm/grh-workbook
;; Package-Requires: ((emacs "29.1"))
;; Keywords: tex, files

;; This program is free software; you can redistribute it and/or modify
;; it under the terms of the GNU General Public License as published by
;; the Free Software Foundation, either version 3 of the License, or
;; (at your option) any later version.

;; This program is distributed in the hope that it will be useful,
;; but WITHOUT ANY WARRANTY; without even the implied warranty of
;; MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
;; GNU General Public License for more details.

;; You should have received a copy of the GNU General Public License
;; along with this program.  If not, see <https://www.gnu.org/licenses/>.

;;; Commentary:

;; Tools for working through the GRH workbook from a checkout of its
;; repository.  This file lives in the checkout's emacs/ directory and
;; finds the workbook relative to itself:
;;
;;   (add-to-list 'load-path "~/work/grh-workbook/emacs")
;;   (autoload 'grh-workbook "grh-workbook" nil t)
;;   (autoload 'grh-workbook-solutions-mode "grh-workbook" nil t)
;;   (with-eval-after-load 'grh-workbook
;;     (keymap-set grh-workbook-solutions-mode-map "C-c h"
;;                 grh-workbook-command-map))
;;
;; M-x grh-workbook lists the sheets in reading order, from the Org
;; guide.  There RET opens a sheet's PDF (offering to download it from
;; the site), t its TeX source, w its HTML page, and s jumps to a
;; section or problem in the source; n/p and M-n/M-p move by sheet and
;; part, d toggles descriptions and / jumps to a sheet by title.
;;
;; Solutions are written in a TeX file of your own, in blocks
;;
;;   \begin{solution}[GRH 5.3.9 pr:height-rational] ... \end{solution}
;;
;; tagged by the problem's number and label.  Labels repeat across
;; sheets; the number picks among sheets sharing one.  In that file,
;; turn on `grh-workbook-solutions-mode' and use the commands of
;; `grh-workbook-command-map':
;;
;; - `grh-workbook-solution-insert' inserts a problem's statement, with
;;   the sheet's macros expanded and references numbered, and an empty
;;   solution block.
;; - `grh-workbook-solution-send' puts the solution at point into the
;;   prompt of a grader: an agent-shell session started in the
;;   workbook, which reads the problem from the sources and referees
;;   the solution.  Later solutions to the same problem go as revisions.
;; - `grh-workbook-ask' starts a question about any labeled item.
;; - `grh-workbook-jump' visits the source of any labeled item.
;;
;; Items are read with completion; the default is the problem at point,
;; else a problem number or site URL in the clipboard.  The grader needs
;; the agent-shell package; `grh-workbook-grader-config' chooses its agent.

;;; Code:

(require 'cl-lib)
(require 'rx)
(require 'seq)
(require 'subr-x)

(declare-function agent-shell--start "agent-shell")
(declare-function agent-shell-insert "agent-shell")
(declare-function agent-shell-select-config "agent-shell")
(declare-function json-read-file "json")
(declare-function xref-push-marker-stack "xref")
(declare-function url-unhex-string "url-util")

(defgroup grh-workbook nil
  "Work through the GRH exercise sheets."
  :group 'applications)

(defcustom grh-workbook-directory
  (expand-file-name "../" (file-name-directory (or load-file-name buffer-file-name)))
  "Directory containing the workbook guide and sheet sources."
  :type 'directory)

(defcustom grh-workbook-url "https://ultronozm.github.io/grh-workbook/"
  "Base URL of the published workbook sheets."
  :type 'string)

(defcustom grh-workbook-cache-directory
  (expand-file-name "grh-workbook/" user-emacs-directory)
  "Directory for PDFs downloaded from the workbook site."
  :type 'directory)

(defcustom grh-workbook-show-descriptions t
  "Whether sheet descriptions are initially visible."
  :type 'boolean)

(defcustom grh-workbook-grader-config nil
  "Agent-shell configuration for the grader, or a function returning one.
For example, `agent-shell-anthropic-make-claude-code-config'.  If nil,
choose the agent with `agent-shell-select-config' when the grader
starts."
  :type '(choice (const :tag "Choose when starting" nil)
                 (function :tag "Function returning a configuration")
                 (sexp :tag "Configuration")))

(defcustom grh-workbook-grader-instructions
  "Write inline math as \\(...\\) and displays as \\[...\\], never with \
dollar signs."
  "Instructions added to each new request to the grader, or nil."
  :type '(choice (const :tag "None" nil) string))

(defcustom grh-workbook-grader-setup-hook nil
  "Hook run in the grader's agent-shell buffer after it starts."
  :type 'hook)

(defface grh-workbook-heading
  '((t :inherit bold))
  "Face for workbook part headings.")

(defun grh-workbook--file (name &optional extension)
  "Return the absolute name of workbook file NAME with EXTENSION."
  (expand-file-name (concat name extension) grh-workbook-directory))

(defconst grh-workbook--tex-syntax
  (let ((table (make-syntax-table)))
    (modify-syntax-entry ?{ "(}" table)
    (modify-syntax-entry ?} "){" table)
    (dolist (char '(?\" ?\( ?\) ?\[ ?\] ?$ ?%))
      (modify-syntax-entry char "." table))
    table)
  "Syntax table in which only braces group, for reading TeX arguments.")

;;;; The index of sheets

(defconst grh-workbook--guides
  '("20261125T012000--grh-workbook__guide.org"
    "20261214T000000--erh-workbook__guide.org"))

(defconst grh-workbook--heading-regexp
  (rx bol "* " (group (+ nonl)) eol))

(defconst grh-workbook--sheet-link
  (rx "[[file:" (group (= 8 digit) "T" (= 6 digit) "--"
                       (+ (not (any "]\n"))) "__workbook")
      ".html]["))

(defconst grh-workbook--entry-regexp
  (concat "^-[ \t]+" grh-workbook--sheet-link
          (rx (group (+ nonl)) "]]" (* blank)
              (optional (group "\\\\") (* blank)) eol)))

(defconst grh-workbook--markup-regexp
  (rx-let ((math (seq "$" (+ (or (seq "\\" nonl) (not (any "$\\\n")))) "$"))
           (edge (or math (not (any "$ \t\n")))))
    (rx (or math
            (seq "[[" (group (+ (not (any "]\n"))))
                 (optional "][" (group (+ (not (any "]\n"))))) "]]")
            (seq (group (or bos (any " \t\n([{\"'")))
                 (group (any "/*_+=~"))
                 (group edge (minimal-match
                               (optional (* (or math (not (any "$\n")))) edge)))
                 (backref 4)
                 (group (or eos (any " \t\n.,!?;:)}]\"'"))))))))

(defun grh-workbook--plain-text (text)
  "Remove the guide's Org markup from TEXT, preserving math."
  (save-match-data
    (let ((start 0) pieces)
      (while (string-match grh-workbook--markup-regexp text start)
        (push (substring text start (match-beginning 0)) pieces)
        ;; The closing boundary can also introduce the next markup span.
        (setq start (or (match-beginning 6) (match-end 0)))
        (push (cond
               ((match-string 1 text)
                (if-let* ((label (match-string 2 text)))
                    (grh-workbook--plain-text label)
                  (match-string 1 text)))
               ((match-string 4 text)
                (concat (match-string 3 text)
                        (grh-workbook--plain-text (match-string 5 text))))
               (t (match-string 0 text)))
              pieces))
      (push (substring text start) pieces)
      (apply #'concat (nreverse pieces)))))

(defun grh-workbook--read-entry (end)
  "Read the matched sheet entry and its description before END."
  (let ((stem (match-string-no-properties 1))
        (title (grh-workbook--plain-text (match-string-no-properties 2)))
        lines)
    (when (match-beginning 3)
      (forward-line 1)
      (while (and (< (point) end)
                  (looking-at (rx (+ blank) (group (not (any " \t\n"))
                                                   (* nonl)))))
        (push (string-trim-right (match-string-no-properties 1)) lines)
        (forward-line 1)))
    (list stem title
          (when lines
            (grh-workbook--plain-text (string-join (nreverse lines) " "))))))

(defun grh-workbook--read-index ()
  "Return the guide's groups as (HEADING NOTE SHEET...) lists."
  (with-temp-buffer
    (dolist (guide grh-workbook--guides)
      (insert-file-contents (grh-workbook--file guide))
      (goto-char (point-max)))
    (goto-char (point-min))
    (let ((case-fold-search nil) groups)
      (let ((end (save-excursion
                   (if (re-search-forward grh-workbook--heading-regexp nil t)
                       (match-beginning 0)
                     (point-max)))))
        (when (re-search-forward (concat grh-workbook--sheet-link (rx "Overview]]"))
                                 end t)
          (push (list nil nil (list (match-string-no-properties 1) "Overview" nil))
                groups)))
      (goto-char (point-min))
      (while (re-search-forward grh-workbook--heading-regexp nil t)
        (let* ((heading (match-string-no-properties 1))
               (start (progn
                        (forward-line 1)
                        (when (looking-at-p "^:PROPERTIES:")
                          (re-search-forward "^:END:$")
                          (forward-line 1))
                        (point)))
               (end (save-excursion
                      (if (re-search-forward grh-workbook--heading-regexp nil t)
                          (match-beginning 0)
                        (point-max))))
               first-entry sheets)
          (unless (member heading '("Sources" "Privacy"))
            (while (re-search-forward grh-workbook--entry-regexp end t)
              (unless first-entry
                (setq first-entry (match-beginning 0)))
              (push (grh-workbook--read-entry end) sheets)))
          (when sheets
            (let ((note (string-trim (buffer-substring-no-properties start first-entry))))
              (push (cons heading (cons (grh-workbook--plain-text note) (nreverse sheets)))
                    groups)))
          (goto-char end)))
      (nreverse groups))))

(defvar-local grh-workbook--sheets nil
  "Alist of (TITLE . POSITION) for the sheets in the index buffer.")

(defvar-local grh-workbook--parts nil
  "Imenu entries for the parts in the index buffer.")

(defun grh-workbook--insert-prose (text &optional description)
  "Insert TEXT as an indented note, hidden with descriptions if DESCRIPTION."
  (let ((start (point))
        (indent "    "))
    (insert indent (replace-regexp-in-string "\n[ \t]*" " " text) "\n")
    (add-text-properties start (point) (list 'face 'shadow 'wrap-prefix indent))
    (when description
      (put-text-property start (point) 'invisible 'grh-workbook-description))))

(defun grh-workbook--insert-sheet (sheet)
  "Insert SHEET, a (STEM TITLE DESCRIPTION) list, and return (TITLE . START)."
  (pcase-let ((`(,stem ,title ,description) sheet)
              (start (point)))
    (insert "  " title)
    (unless (file-exists-p (grh-workbook--file stem ".pdf"))
      (insert (propertize "  [no checkout PDF]" 'face 'shadow)))
    (insert "\n")
    (when description
      (grh-workbook--insert-prose description t))
    (put-text-property start (point) 'grh-workbook-sheet stem)
    (cons title start)))

(defun grh-workbook--revert (&rest _ignored)
  "Reread the guide into the index buffer, keeping the current sheet."
  (let ((sheet (get-text-property (point) 'grh-workbook-sheet))
        (groups (grh-workbook--read-index))
        (inhibit-read-only t)
        restored)
    (erase-buffer)
    (setq grh-workbook--sheets nil grh-workbook--parts nil)
    (pcase-dolist (`(,heading ,note . ,sheets) groups)
      (when (and heading (not (bobp)))
        (insert "\n"))
      (let ((start (point)))
        (when heading
          (insert (propertize heading 'face 'grh-workbook-heading) "\n")
          (unless (string-empty-p note)
            (grh-workbook--insert-prose note)))
        (let ((items (mapcar #'grh-workbook--insert-sheet sheets)))
          (when heading
            (push (cons heading (cons (cons heading start) items))
                  grh-workbook--parts))
          (dolist (item items)
            (push item grh-workbook--sheets)
            (when (equal sheet (get-text-property (cdr item) 'grh-workbook-sheet))
              (setq restored (cdr item)))))))
    (setq grh-workbook--sheets (nreverse grh-workbook--sheets)
          grh-workbook--parts (nreverse grh-workbook--parts))
    (goto-char (or restored (point-min)))
    (set-buffer-modified-p nil)
    t))

(defun grh-workbook--imenu-index ()
  "Return the index buffer's Imenu index."
  (let ((overview (assoc "Overview" grh-workbook--sheets)))
    (copy-tree (if overview (cons overview grh-workbook--parts)
                 grh-workbook--parts))))

(defun grh-workbook--sheet-at-point ()
  "Return the file stem of the sheet at point."
  (or (get-text-property (point) 'grh-workbook-sheet)
      (user-error "No workbook sheet at point")))

(defun grh-workbook--sheet-url (stem extension)
  "Return the site URL of sheet STEM with EXTENSION."
  (concat (file-name-as-directory grh-workbook-url) stem extension))

(defun grh-workbook--pdf ()
  "Return the PDF of the sheet at point, offering to download it."
  (let* ((stem (grh-workbook--sheet-at-point))
         (local (grh-workbook--file stem ".pdf"))
         (cached (expand-file-name (concat stem ".pdf") grh-workbook-cache-directory)))
    (cond
     ((file-exists-p local) local)
     ((file-exists-p cached) cached)
     ((y-or-n-p (format "Download %s.pdf? " stem))
      (require 'url)
      (make-directory grh-workbook-cache-directory t)
      (let ((temporary (make-temp-file
                        (expand-file-name ".download-" grh-workbook-cache-directory))))
        (unwind-protect
            (progn
              (url-copy-file (grh-workbook--sheet-url stem ".pdf") temporary t)
              (with-temp-buffer
                (insert-file-contents-literally temporary nil 0 5)
                (unless (looking-at-p "%PDF-")
                  (user-error "The workbook site did not return a PDF")))
              (rename-file temporary cached t)
              cached)
          (when (file-exists-p temporary)
            (delete-file temporary))))))))

(defun grh-workbook-open-pdf ()
  "Visit the sheet's PDF, offering to download it if needed."
  (interactive)
  (when-let* ((file (grh-workbook--pdf)))
    (find-file file)))

(defun grh-workbook-open-pdf-other-window ()
  "Visit the sheet's PDF in another window."
  (interactive)
  (when-let* ((file (grh-workbook--pdf)))
    (find-file-other-window file)))

(defun grh-workbook-open-source ()
  "Visit the sheet's TeX source."
  (interactive)
  (find-file (grh-workbook--file (grh-workbook--sheet-at-point) ".tex")))

(defun grh-workbook-browse-html ()
  "Open the sheet's HTML page in a browser."
  (interactive)
  (require 'browse-url)
  (browse-url (grh-workbook--sheet-url (grh-workbook--sheet-at-point) ".html")))

(defun grh-workbook--source-index ()
  "Return completion candidates and positions in the current TeX buffer."
  (save-excursion
    (goto-char (point-min))
    (let ((case-fold-search nil) (parse-sexp-lookup-properties nil) entries)
      (while (re-search-forward
              (rx bol (* blank)
                  (or (group "\\section" (optional "*") (* space) "{")
                      (seq (*? (not (any "%\n")))
                           (group "\\label{" (group "pr:" (+ (not (any "}\n")))) "}"))))
              nil t)
        (if (match-beginning 1)
            (let* ((position (match-beginning 1))
                   (open (1- (point)))
                   (end (with-syntax-table grh-workbook--tex-syntax
                          (scan-sexps open 1)))
                   (title (buffer-substring-no-properties (1+ open) (1- end))))
              (goto-char end)
              (when (looking-at (rx (* space) "\\label{"
                                    (group "sec:" (+ (not (any "}\n")))) "}"))
                (setq title (format "%s (%s)" title (match-string-no-properties 1))))
              (push (cons title position) entries))
          (push (cons (match-string-no-properties 3) (match-beginning 2)) entries)))
      (nreverse entries))))

(defun grh-workbook-jump-to-source ()
  "Choose a section or problem and jump to it in the sheet's TeX source."
  (interactive)
  (let* ((file (grh-workbook--file (grh-workbook--sheet-at-point) ".tex"))
         (buffer (find-file-noselect file))
         (entries (with-current-buffer buffer (grh-workbook--source-index))))
    (unless entries
      (user-error "No sections or problems in this sheet"))
    (let ((choice (completing-read "Section or problem: " entries nil t)))
      (switch-to-buffer buffer)
      (goto-char (cdr (assoc choice entries))))))

(defun grh-workbook--move (positions backward unit)
  "Move to the next of POSITIONS, or the previous if BACKWARD.
UNIT names the positions in the error message when there is none."
  (let ((here (line-beginning-position)) destination)
    (dolist (position positions)
      (when (if backward (< position here)
              (and (> position here) (not destination)))
        (setq destination position)))
    (if destination
        (goto-char destination)
      (user-error "No %s %s" (if backward "previous" "next") unit))))

(defun grh-workbook-next-sheet ()
  "Move to the next sheet."
  (interactive)
  (grh-workbook--move (mapcar #'cdr grh-workbook--sheets) nil "sheet"))

(defun grh-workbook-previous-sheet ()
  "Move to the previous sheet."
  (interactive)
  (grh-workbook--move (mapcar #'cdr grh-workbook--sheets) t "sheet"))

(defun grh-workbook-next-part ()
  "Move to the next part heading."
  (interactive)
  (grh-workbook--move (mapcar #'cdadr grh-workbook--parts) nil "part"))

(defun grh-workbook-previous-part ()
  "Move to the previous part heading."
  (interactive)
  (grh-workbook--move (mapcar #'cdadr grh-workbook--parts) t "part"))

(defun grh-workbook-toggle-descriptions ()
  "Toggle visibility of the sheet descriptions."
  (interactive)
  (if (memq 'grh-workbook-description buffer-invisibility-spec)
      (remove-from-invisibility-spec 'grh-workbook-description)
    (add-to-invisibility-spec 'grh-workbook-description)))

(defun grh-workbook-jump-to-sheet ()
  "Choose a workbook sheet and jump to it in the index."
  (interactive)
  (let ((choice (completing-read "Workbook sheet: " grh-workbook--sheets nil t)))
    (goto-char (cdr (assoc choice grh-workbook--sheets)))))

(defvar-keymap grh-workbook-mode-map
  :doc "Keymap for `grh-workbook-mode'."
  "RET" #'grh-workbook-open-pdf
  "o" #'grh-workbook-open-pdf-other-window
  "t" #'grh-workbook-open-source
  "w" #'grh-workbook-browse-html
  "s" #'grh-workbook-jump-to-source
  "n" #'grh-workbook-next-sheet
  "p" #'grh-workbook-previous-sheet
  "M-n" #'grh-workbook-next-part
  "M-p" #'grh-workbook-previous-part
  "d" #'grh-workbook-toggle-descriptions
  "/" #'grh-workbook-jump-to-sheet
  "g" #'revert-buffer
  "q" #'quit-window)

(define-derived-mode grh-workbook-mode special-mode "GRH Workbook"
  "Browse the GRH workbook's parts and exercise sheets.

\\{grh-workbook-mode-map}"
  (setq-local word-wrap t
              truncate-lines nil
              buffer-invisibility-spec nil
              revert-buffer-function #'grh-workbook--revert
              imenu-create-index-function #'grh-workbook--imenu-index
              imenu-auto-rescan t
              outline-regexp "^[^ \t\n]")
  (unless grh-workbook-show-descriptions
    (add-to-invisibility-spec 'grh-workbook-description)))

;;;###autoload
(defun grh-workbook ()
  "Open the GRH workbook index."
  (interactive)
  (let ((buffer (get-buffer-create "*GRH workbook*")))
    (with-current-buffer buffer
      (unless (derived-mode-p 'grh-workbook-mode)
        (grh-workbook-mode))
      (when (zerop (buffer-size))
        (grh-workbook--revert)))
    (pop-to-buffer-same-window buffer)))

;;;; Labeled items

(defvar grh-workbook--index-cache nil
  "Cons of a cache key and the value of `grh-workbook--index'.")

(defun grh-workbook--scan-sheet (sheet chapter)
  "Scan SHEET (a base name) in chapter CHAPTER, as LaTeX would number it.
Insert the sheet into the current buffer.  Return its labeled
sections, numbered environments and equations, in order, as plists
with :label, :number, :file, :kind (the environment, or \"section\")
and :statement (the body, or the title of a section)."
  (insert-file-contents (grh-workbook--file sheet ".tex"))
  (let ((counter (make-hash-table :test #'equal)) ; env -> counter
        (reset (make-hash-table :test #'equal))   ; counter -> per section?
        (value (make-hash-table :test #'equal))   ; counter -> value
        (chapter-prefixed nil)
        (prefix (if (equal chapter "Overview") "Overview " (concat chapter ".")))
        (section 0)
        (file (concat sheet ".tex"))
        items)
    (puthash "equation" "equation" counter)
    (puthash "multline" "equation" counter)
    (puthash "equation" t reset)
    (while (re-search-forward
            (concat "^\\\\newtheorem{\\([A-Za-z]+\\)}"
                    "\\(?:\\[\\([A-Za-z]+\\)\\]\\)?{[^}]*}"
                    "\\(\\[section\\]\\)?")
            nil t)
      (let ((env (match-string 1)))
        (puthash env (or (match-string 2) env) counter)
        (when (match-beginning 3) (puthash env t reset))))
    (goto-char (point-min))
    (while (re-search-forward
            "\\\\renewcommand{\\\\the\\([A-Za-z]+\\)}{\\\\thechap\\." nil t)
      (push (match-string 1) chapter-prefixed))
    (goto-char (point-min))
    (with-syntax-table grh-workbook--tex-syntax
      (while (re-search-forward
              (concat "^[^%\n]*?\\(?:\\\\section\\(\\*\\)?{"
                      "\\|\\\\begin{\\("
                      (regexp-opt (hash-table-keys counter))
                      "\\)}\\)")
              nil t)
        (if (not (match-beginning 2))
            (unless (match-beginning 1)
              (setq section (1+ section))
              (maphash (lambda (name _) (when (gethash name reset)
                                          (puthash name 0 value)))
                       value)
              (let ((start (point)))
                (backward-char)
                (forward-sexp)
                (when (looking-at "[ \t]*\\\\label{\\([^}]+\\)}")
                  (push (list :label (match-string-no-properties 1)
                              :number (format "%s%d" prefix section)
                              :file file
                              :kind "section"
                              :statement (buffer-substring-no-properties
                                          start (1- (point))))
                        items))))
          (let* ((env (match-string-no-properties 2))
                 (name (gethash env counter))
                 (n (puthash name (1+ (gethash name value 0)) value))
                 (number (cond ((gethash name reset)
                                (format "%s%d.%d" prefix section n))
                               ((member name chapter-prefixed)
                                (format "%s.%d" chapter n))
                               (t (number-to-string n))))
                 (end (save-excursion
                        (search-forward (format "\\end{%s}" env) nil t)))
                 (label
                  (save-excursion
                    (when (looking-at (rx "[" (* (or (not (any "[]"))
                                                       (seq "[" (* (not (any "]"))) "]")))
                                             "]"))
                      (goto-char (match-end 0)))
                    (when (if (member env '("equation" "multline"))
                              (re-search-forward "\\\\label{\\([^}]+\\)}" end t)
                            (looking-at "[ \t\n]*\\\\label{\\([^}]+\\)}"))
                      (match-string-no-properties 1)))))
            (when (and label end)
              (push (list :label label
                          :number number
                          :file file
                          :kind env
                          :statement
                          (string-trim
                           (replace-regexp-in-string
                            "\\\\label{[^}]*}" ""
                            (buffer-substring-no-properties
                             (point) (- end (length env) 6)))))
                    items))))))
    (nreverse items)))

(defun grh-workbook--index ()
  "Return (ITEMS . NUMBERS) for the workbook's chapters, cached.
ITEMS are the labeled items, as from `grh-workbook--scan-sheet', in
workbook order.  NUMBERS maps (FILE . LABEL) to a number.  Chapter
numbers come from chapters.tex."
  (let* ((chapters (grh-workbook--file "chapters.tex"))
         (sheets (with-temp-buffer
                   (insert-file-contents chapters)
                   (let (sheets)
                     (while (re-search-forward
                             "chapters@set{\\([^}]+__workbook\\)}{\\([^}]+\\)}"
                             nil t)
                       (push (cons (match-string 1) (match-string 2)) sheets))
                     ;; The Overview has its own section numbers.
                     (cons '("20261127T100000--overview__workbook" . "Overview")
                           (nreverse sheets)))))
         (key (mapcar (lambda (f)
                        (file-attribute-modification-time (file-attributes f)))
                      (cons chapters
                            (mapcar (lambda (s) (grh-workbook--file (car s) ".tex"))
                                    sheets)))))
    (unless (equal key (car grh-workbook--index-cache))
      (let ((numbers (make-hash-table :test #'equal))
            items)
        (pcase-dolist (`(,sheet . ,chapter) sheets)
          (with-temp-buffer
            (push (grh-workbook--scan-sheet sheet chapter) items)))
        (setq items (apply #'append (nreverse items)))
        (dolist (item items)
          (puthash (cons (plist-get item :file) (plist-get item :label))
                   (plist-get item :number) numbers))
        (setq grh-workbook--index-cache (cons key (cons items numbers)))))
    (cdr grh-workbook--index-cache)))

(defun grh-workbook--items ()
  "Return the workbook's labeled items; see `grh-workbook--index'."
  (car (grh-workbook--index)))

(defun grh-workbook--problems ()
  "Return the workbook's problems; see `grh-workbook--index'."
  (seq-filter (lambda (item) (equal (plist-get item :kind) "problem"))
              (grh-workbook--items)))

(defun grh-workbook--resolve-refs (text file)
  "Replace \\ref and \\eqref in TEXT, from sheet FILE, by numbers.
References into other sheets go through FILE's \\externaldocument
prefixes.  Unknown targets become their labels."
  (let ((numbers (cdr (grh-workbook--index)))
        (prefixes (with-temp-buffer
                    (insert-file-contents (grh-workbook--file file))
                    (let (prefixes)
                      (while (re-search-forward
                              "\\\\externaldocument\\[\\([^]]+\\)\\]{\\([^}]+\\)}"
                              nil t)
                        (push (cons (match-string 1)
                                    (concat (match-string 2) ".tex"))
                              prefixes))
                      prefixes))))
    (replace-regexp-in-string
     "\\\\\\(eq\\)?ref{\\([^}]+\\)}"
     (lambda (match)
       (let* ((eq (match-beginning 1))
              (label (match-string 2 match))
              (prefix (seq-find (lambda (p) (string-prefix-p (car p) label))
                                prefixes))
              (number (if prefix
                          (gethash (cons (cdr prefix)
                                         (substring label (length (car prefix))))
                                   numbers)
                        (gethash (cons file label) numbers)))
              (shown (or number (format "\\textup{%s}" label))))
         (if eq (format "(%s)" shown) shown)))
     text t t)))

(defun grh-workbook--qualify-number (number)
  "Recognize GRH solution blocks written before the merger."
  (if (and number (string-match-p (rx bos (optional "S") digit) number))
      (concat "GRH " number)
    number))

(defun grh-workbook--find (label &optional number)
  "Return the problem with LABEL, using NUMBER to choose among several.
Ask when NUMBER does not settle it."
  (let ((matches (seq-filter (lambda (p) (equal (plist-get p :label) label))
                             (grh-workbook--problems))))
    (setq number (grh-workbook--qualify-number number))
    (cond ((null matches) (user-error "No workbook problem labeled %s" label))
          ((null (cdr matches)) (car matches))
          ((seq-find (lambda (p) (equal (plist-get p :number) number)) matches))
          (t (grh-workbook-read-problem matches (format "Which %s? " label))))))

(defun grh-workbook--tag (problem)
  "Return the solution-block tag of PROBLEM, such as \"GRH 5.3.9 pr:foo\"."
  (string-join (delq nil (list (plist-get problem :number)
                               (plist-get problem :label)))
               " "))

(defun grh-workbook--clipboard-item (items)
  "Return the one of ITEMS suggested by the clipboard, or nil.
Accepts a number such as GRH 5.3.9, or a site URL ending in #LABEL."
  (require 'url-util)
  (when-let* ((text (ignore-errors (current-kill 0 t)))
              (text (string-trim (url-unhex-string text))))
    (cond ((string-match-p (rx bos (optional (+ upper) " ") (* upper)
                              (+ digit) (+ "." (+ digit)) eos) text)
           (setq text (grh-workbook--qualify-number text))
           (seq-find (lambda (p) (equal (plist-get p :number) text)) items))
          ((string-match "/\\([^/#]+__workbook\\)\\.html#\\([^ \t\n#]+\\)\\'"
                         text)
           (let ((file (concat (match-string 1 text) ".tex"))
                 (label (match-string 2 text)))
             (seq-find (lambda (p) (and (equal (plist-get p :file) file)
                                        (equal (plist-get p :label) label)))
                       items))))))

(defun grh-workbook--kind-name (item)
  "Return the capitalized kind of ITEM, such as \"Definition\"."
  (let ((kind (plist-get item :kind)))
    (if (equal kind "multline") "Equation" (capitalize kind))))

(defun grh-workbook--describe (item)
  "Return a description of ITEM such as \"Definition 39.4.2 (def:gauge)\"."
  (format "%s %s (%s)" (grh-workbook--kind-name item) (plist-get item :number)
          (plist-get item :label)))

(defun grh-workbook-read-item (&optional items prompt default)
  "Read one of ITEMS (default: all labeled items) and return it.
Prompt with PROMPT.  The default choice is DEFAULT, else what the
clipboard suggests."
  (let* ((items (or items (grh-workbook--items)))
         (table (make-hash-table :test #'equal))
         (candidates
          (mapcar (lambda (p)
                    (let ((string
                           (format "%-8s %-11s %-26s %s"
                                   (plist-get p :number)
                                   (grh-workbook--kind-name p)
                                   (plist-get p :label)
                                   (truncate-string-to-width
                                    (replace-regexp-in-string
                                     "[ \t\n]+" " " (plist-get p :statement))
                                    100))))
                      (puthash string p table)
                      string))
                  items))
         (suggested (or default (grh-workbook--clipboard-item items)))
         (default (seq-find (lambda (c) (eq (gethash c table) suggested))
                            candidates))
         (choice (completing-read
                  (or prompt "Item: ")
                  (lambda (string pred action)
                    (if (eq action 'metadata)
                        '(metadata (display-sort-function . identity))
                      (complete-with-action action candidates string pred)))
                  nil t nil nil default)))
    (or (gethash choice table) (user-error "Nothing chosen"))))

(defun grh-workbook-read-problem (&optional problems prompt)
  "Read one of PROBLEMS (default: all problems) and return it.
Prompt with PROMPT."
  (grh-workbook-read-item (or problems (grh-workbook--problems))
                          (or prompt "Problem: ")))

(defun grh-workbook--problem-at-point ()
  "Return the problem of the tagged problem or solution block at point.
Return nil if point is not in such a block."
  (save-excursion
    (let ((pos (point)))
      (end-of-line)
      (when (re-search-backward
             (concat "\\\\begin{\\(problem\\|solution\\)}"
                     "\\[\\(?:\\(\\(?:[A-Z]+ \\)?[A-Z]*[0-9.]+\\) +\\)?\\(pr:[^]]+\\)\\]")
             nil t)
        (let ((env (match-string-no-properties 1))
              (number (match-string-no-properties 2))
              (label (match-string-no-properties 3)))
          (when (and (search-forward (format "\\end{%s}" env) nil t)
                     (<= pos (point)))
            (grh-workbook--find label number)))))))

(defun grh-workbook-jump (item)
  "Visit the source of workbook ITEM, read with completion.
The default is the problem at point, else what the clipboard suggests.
\\[xref-go-back] returns."
  (interactive (list (grh-workbook-read-item
                      nil "Jump to: " (grh-workbook--problem-at-point))))
  (require 'xref)
  (xref-push-marker-stack)
  (find-file (grh-workbook--file (plist-get item :file)))
  (widen)
  (goto-char (point-min))
  (unless (search-forward (format "\\label{%s}" (plist-get item :label)) nil t)
    (user-error "%s is no longer in %s" (plist-get item :label)
                (plist-get item :file)))
  (beginning-of-line)
  (recenter 3))

;;;; Writing solutions

(defun grh-workbook--read-group ()
  "Read a TeX argument at point and return its text without braces.
Move point past it."
  (skip-chars-forward " \t\n")
  (cond ((eq (char-after) ?{)
         (let ((start (point)))
           (forward-sexp)
           (buffer-substring-no-properties (1+ start) (1- (point)))))
        ((looking-at "\\\\\\(?:[A-Za-z]+\\|.\\)\\|.")
         (goto-char (match-end 0))
         (match-string-no-properties 0))))

(defun grh-workbook--sheet-macros (file)
  "Return the \\newcommand macros of sheet FILE as (NAME NARGS BODY)."
  (with-temp-buffer
    (insert-file-contents (grh-workbook--file file))
    (when (search-forward "\\begin{document}" nil t)
      (narrow-to-region (point-min) (point)))
    (goto-char (point-min))
    (with-syntax-table grh-workbook--tex-syntax
      (let (macros)
        (while (re-search-forward
                (concat "^\\\\\\(?:re\\|provide\\)?newcommand\\*?"
                        "{?\\\\\\([A-Za-z]+\\)}?\\(?:\\[\\([0-9]\\)\\]\\)?"
                        "\\(\\[\\)?")
                nil t)
          ;; Macros with an optional argument are left alone.
          (unless (match-beginning 3)
            (let ((name (match-string-no-properties 1))
                  (nargs (string-to-number (or (match-string 2) "0"))))
              (push (list name nargs (grh-workbook--read-group)) macros))))
        macros))))

(defun grh-workbook--expand-macros (text macros)
  "Expand MACROS, as from `grh-workbook--sheet-macros', in TEXT."
  (with-temp-buffer
    (insert text)
    (goto-char (point-min))
    (with-syntax-table grh-workbook--tex-syntax
      (let ((budget 1000))
        (while (and (> budget 0)
                    (re-search-forward "\\\\\\([A-Za-z]+\\)" nil t))
          (when-let* ((macro (assoc (match-string 1) macros)))
            (let ((start (match-beginning 0))
                  (body (nth 2 macro))
                  args)
              (dotimes (_ (nth 1 macro))
                (push (grh-workbook--read-group) args))
              (setq args (nreverse args))
              (setq body (replace-regexp-in-string
                          "#\\([1-9]\\)"
                          (lambda (m)
                            (or (nth (1- (string-to-number (substring m 1)))
                                     args)
                                ""))
                          body t t))
              ;; Keep a macro name from running into following letters.
              (when (and (string-match-p "\\\\[A-Za-z]+\\'" body)
                         (looking-at "[A-Za-z]"))
                (setq body (concat body " ")))
              (delete-region start (point))
              (goto-char start)
              (insert body)
              (goto-char start)
              (setq budget (1- budget)))))))
    (buffer-string)))

(defun grh-workbook-solution-insert (problem)
  "Insert the statement of PROBLEM and an empty solution block.
The sheet's own macros are expanded in the statement and its
references replaced by numbers, so that it typesets in any document."
  (interactive (list (grh-workbook-read-problem)))
  (let* ((file (plist-get problem :file))
         (tag (grh-workbook--tag problem))
         (statement (grh-workbook--resolve-refs
                     (grh-workbook--expand-macros (plist-get problem :statement)
                                                  (grh-workbook--sheet-macros file))
                     file)))
    (unless (bolp) (insert "\n"))
    (insert (format "\\begin{problem}[%s]\n%s\n\\end{problem}\n\n" tag statement)
            (format "\\begin{solution}[%s]\n" tag))
    (save-excursion (insert "\n\\end{solution}\n"))))

;;;; The grader

(defvar grh-workbook--grader-buffer nil
  "The agent-shell buffer used as the grader.")

(defvar grh-workbook--grader-sent nil
  "Problems, as (FILE . LABEL), already sent to the current grader.")

(defun grh-workbook--instruction ()
  "Return the referee instruction from the workbook's config.json."
  (require 'json)
  (let-alist (json-read-file (grh-workbook--file "config.json"))
    .modules.exercises.feedback.instruction))

(defun grh-workbook--with-instructions (text)
  "Return TEXT followed by `grh-workbook-grader-instructions'."
  (if (member grh-workbook-grader-instructions '(nil ""))
      text
    (concat text "  " grh-workbook-grader-instructions)))

(defun grh-workbook-grader ()
  "Return the grader's agent shell, starting one in the workbook if needed.
See `grh-workbook-grader-config' and `grh-workbook-grader-setup-hook'."
  (require 'agent-shell)
  (unless (buffer-live-p grh-workbook--grader-buffer)
    (let ((config (copy-alist
                   (cond ((functionp grh-workbook-grader-config)
                          (funcall grh-workbook-grader-config))
                         (grh-workbook-grader-config)
                         (t (agent-shell-select-config
                             :prompt "Grader agent: "))))))
      (setf (alist-get :buffer-name config) "GRH grader")
      (setq grh-workbook--grader-sent nil
            grh-workbook--grader-buffer
            (agent-shell--start :config config
                                :no-focus t
                                :new-session t
                                :session-strategy 'new
                                :cwd (expand-file-name grh-workbook-directory)))
      (with-current-buffer grh-workbook--grader-buffer
        (run-hooks 'grh-workbook-grader-setup-hook))))
  grh-workbook--grader-buffer)

(defun grh-workbook--solution-block ()
  "Return (PROBLEM . BODY) for the solution block around point, or nil."
  (save-excursion
    (let ((pos (point)))
      (end-of-line)
      (when (re-search-backward
             "\\\\begin{solution}\\[\\(?:\\(\\(?:[A-Z]+ \\)?[A-Z]*[0-9.]+\\) +\\)?\\(pr:[^]]+\\)\\]"
             nil t)
        (let ((number (match-string-no-properties 1))
              (label (match-string-no-properties 2))
              (start (match-end 0)))
          (when (and (search-forward "\\end{solution}" nil t)
                     (<= pos (point)))
            (let ((body (string-trim (buffer-substring-no-properties
                                      start (match-beginning 0)))))
              (cons (grh-workbook--find label number) body))))))))

(defun grh-workbook-solution-send (&optional submit)
  "Put a solution into the grader's prompt and switch to it.
Inside a \\begin{solution}[NUMBER LABEL] block, use that block.
Otherwise use the region, asking which problem it solves.
The first message for a problem in a grader session asks for a
review; later ones give the revision.  The prompt is left unsent,
so that the model and mode can be chosen first; with prefix arg
SUBMIT, submit it at once and stay in the current buffer."
  (interactive "P")
  (pcase-let* ((`(,problem . ,body)
                (if (use-region-p)
                    (cons (grh-workbook-read-problem)
                          (string-trim (buffer-substring-no-properties
                                        (region-beginning) (region-end))))
                  (or (grh-workbook--solution-block)
                      (user-error "Not in a solution block and no region"))))
               (id (cons (plist-get problem :file) (plist-get problem :label)))
               (name (format "Problem %s (%s)"
                             (or (plist-get problem :number) "?")
                             (plist-get problem :label)))
               (buffer (if (string-empty-p body)
                           (user-error "The solution is empty")
                         (grh-workbook-grader)))
               (text
                (if (member id grh-workbook--grader-sent)
                    (format "Revised solution to %s:\n\n%s" name body)
                  (format "Referee my solution to %s, in %s.  Read the \
problem there, with the definitions and earlier problems it depends on and \
anything it cites.  Don't reveal the sheet's hint or official solution unless \
I ask, and don't edit any files.  I may send revisions or questions later.

%s

My solution:

%s"
                          name (plist-get problem :file)
                          (grh-workbook--with-instructions
                           (grh-workbook--instruction))
                          body))))
    (agent-shell-insert :text text :submit submit :no-focus t
                        :shell-buffer buffer)
    (cl-pushnew id grh-workbook--grader-sent :test #'equal)
    (deactivate-mark)
    (if submit
        (display-buffer buffer)
      (pop-to-buffer buffer))))

(defun grh-workbook-ask (item)
  "Start a question about workbook ITEM in the grader.
The default is the problem at point, else what the clipboard suggests.
An active region becomes the start of the question.  The prompt is
left unsent, with point at its end."
  (interactive (list (grh-workbook-read-item
                      nil "Ask about: " (grh-workbook--problem-at-point))))
  (let* ((question (when (use-region-p)
                     (string-trim (buffer-substring-no-properties
                                   (region-beginning) (region-end)))))
         (buffer (grh-workbook-grader))
         (text (format "%s\n\n%s"
                       (grh-workbook--with-instructions
                        (format "A question about %s, in %s.  Read it there, \
with what it depends on.  Don't edit files."
                                (grh-workbook--describe item)
                                (plist-get item :file)))
                       (or question ""))))
    (deactivate-mark)
    (agent-shell-insert :text text :no-focus t :shell-buffer buffer)
    (pop-to-buffer buffer)
    (goto-char (point-max))))

;;;; Minor mode for a file of solutions

(defvar-keymap grh-workbook-command-map
  :doc "Commands for working through the workbook from a TeX buffer.
Bind this map to a prefix key, for example in
`grh-workbook-solutions-mode-map'."
  "b" #'grh-workbook
  "j" #'grh-workbook-jump
  "a" #'grh-workbook-ask
  "s" #'grh-workbook-solution-send
  "i" #'grh-workbook-solution-insert)

(defvar-keymap grh-workbook-solutions-mode-map
  :doc "Keymap for `grh-workbook-solutions-mode'.
It is empty by default; bind `grh-workbook-command-map' to a prefix
here.")

;;;###autoload
(define-minor-mode grh-workbook-solutions-mode
  "Work through the GRH workbook from a TeX buffer of solutions.
Solutions go in blocks \\begin{solution}[NUMBER LABEL] ...
\\end{solution}; `grh-workbook-solution-insert' starts one.

The mode's keymap, `grh-workbook-solutions-mode-map', is empty
until you bind a prefix to `grh-workbook-command-map' there:

\\{grh-workbook-command-map}"
  :lighter " GRH")

(provide 'grh-workbook)
;;; grh-workbook.el ends here
