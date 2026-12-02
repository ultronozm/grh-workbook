;;; -*- lexical-binding: t; -*-
;;; tex2html-local.el --- GRH workbook HTML postprocessing

;;; Commentary:

;; Site-specific additions to the tex-site converter, loaded through
;; config.json (build.elisp).  They run on
;; `tex2html-postprocess-html-functions', after the engine has resolved
;; \ref, \eqref, section and statement numbers, citations and the table
;; of contents from the aux files.
;;
;; - Unlabelled theorem-like environments continue their counter within
;;   the section (Problem 2.1.3), instead of pandoc's running count.
;; - Fold Lean remarks before exercises groups problems into cards.

;;; Code:

(require 'cl-lib)
(require 'sgml-mode)
(require 'subr-x)
(require 'xml)

(defvar tex2html-theorem-names)
(declare-function tex2html-label-number-hash-table "tex2html")

(defun tex2html-local--div-end (beg)
  "Return the end of the element starting at BEG."
  (save-excursion
    (goto-char beg)
    (sgml-skip-tag-forward 1)
    (point)))

(defun tex2html-local--theorems (texfile)
  "Return the \\newtheorem environments of TEXFILE and their counters.
The value is a hash table mapping each environment to the counter it
is numbered with: itself, or COUNTER for \\newtheorem{ENV}[COUNTER]."
  (let ((map (make-hash-table :test 'equal)))
    (when (file-exists-p texfile)
      (with-temp-buffer
        (insert-file-contents texfile)
        (goto-char (point-min))
        (while (re-search-forward
                "^[ \t]*\\\\newtheorem{\\([^}]+\\)}\\(?:\\[\\([^]]+\\)\\]\\)?" nil t)
          (puthash (match-string 1) (or (match-string 2) (match-string 1))
                   map))))
    map))

(defun tex2html-local-fix-theorem-numbers (auxfile)
  "Number theorem-like divs as LaTeX does, using AUXFILE.
Labeled environments take their number from the aux file.  Unlabeled
ones continue the count of their counter within the current section, as
for \\newtheorem{problem}{Problem}[section].  Environments declared
with \\newtheorem in the note are handled too, and those declared as
\\newtheorem{ENV}[COUNTER] share COUNTER."
  (let* ((labels (tex2html-label-number-hash-table auxfile))
         (theorems (tex2html-local--theorems
                    (concat (file-name-sans-extension auxfile) ".tex")))
         (counters (make-hash-table :test 'equal))
         (env-re (regexp-opt (append tex2html-theorem-names
                                     (hash-table-keys theorems))))
         prefix)
    (goto-char (point-min))
    (while (re-search-forward
            (concat "<h1\\([^>]*\\)>\\|<div\\(?: id=\"\\([^\"]+\\)\"\\)? class=\"\\("
                    env-re "\\)\"[^>]*>")
            nil t)
      (if (match-beginning 1)
          (let ((attrs (match-string 1)))
            (unless (string-match-p "unnumbered" attrs)
              (clrhash counters)
              (setq prefix
                    (and (string-match "id=\"\\([^\"]+\\)\"" attrs)
                         (gethash (match-string 1 attrs) labels)))))
        (let* ((label (match-string 2))
               (env (gethash (match-string 3) theorems (match-string 3)))
               (end (tex2html-local--div-end (match-beginning 0)))
               (number (and label (gethash label labels))))
          (if number
              (when (string-match "\\([0-9]+\\)\\'" number)
                (puthash env (string-to-number (match-string 1 number))
                         counters))
            (let ((n (1+ (gethash env counters 0))))
              (puthash env n counters)
              (setq number (if prefix (format "%s.%d" prefix n)
                             (number-to-string n)))))
          (when (re-search-forward
                 "<strong>\\([^<]*?\\) [0-9.]+</strong>" end t)
            (replace-match (concat "<strong>\\1 " number "</strong>")
                           t nil)))))))

(defun tex2html-local-add-leanremark (_auxfile)
  "Load Lean remark folding on sheets with labeled problems."
  (goto-char (point-min))
  (when (re-search-forward "<div id=\"[^\"]+\" class=\"problem\"" nil t)
    (tex2html-insert-head "<script src=\"leanremark.js\" defer></script>\n")))

(defun tex2html-local-add-reference-previews (auxfile)
  "Add reference preview assets and the chapter number for AUXFILE."
  (when-let* ((number (gethash "chap" (tex2html-label-number-hash-table auxfile))))
    (goto-char (point-min))
    (search-forward "</head>")
    (goto-char (match-beginning 0))
    (insert "<meta name=\"workbook-chapter\" content=\""
            (xml-escape-string number) "\">\n"
            "<link rel=\"stylesheet\" href=\"reference-preview.css\">\n"
            "<script src=\"reference-preview.js\" defer></script>\n")))

(defun tex2html-local-index-counts ()
  "Keep chapter counts on the guide's list entries and Overview paragraph."
  (goto-char (point-min))
  (while (re-search-forward
          "\\(<a [^>]*?\\)\\( data-sheet-progress=\"[^\"]*\" data-sheet-problems=\"[^\"]*\"\\)" nil t)
    (unless (save-excursion
              (goto-char (match-beginning 0))
              (skip-chars-backward " \t\r\n")
              (or (looking-back "<li>" (- (point) 4))
                  (looking-back "<p>" (- (point) 3))))
      (replace-match "" t t nil 2))))

(add-hook 'tex2html-index-postprocess-html-functions #'tex2html-local-index-counts t)
(add-hook 'tex2html-postprocess-html-functions #'tex2html-local-fix-theorem-numbers)
(add-hook 'tex2html-postprocess-html-functions #'tex2html-local-add-leanremark t)
(add-hook 'tex2html-postprocess-html-functions #'tex2html-local-add-reference-previews t)

(provide 'tex2html-local)
;;; tex2html-local.el ends here
