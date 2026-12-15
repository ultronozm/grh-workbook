;;; grh-workbook.el --- Work through the GRH exercise sheets  -*- lexical-binding: t; -*-

;; Copyright (C) 2026  Paul D. Nelson

;; Author: Paul D. Nelson <ultrono@gmail.com>
;; Maintainer: Paul D. Nelson <ultrono@gmail.com>
;; Version: 0.2
;; URL: https://github.com/ultronozm/grh-workbook
;; Package-Requires: ((emacs "29.1") (tex-site-workbook "0.2"))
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

;; The tools for working through this workbook are now
;; tex-site-workbook.el, in the emacs/ directory of tex-site
;; (https://github.com/ultronozm/tex-site), which works with any
;; tex-site workbook.  See its Commentary for setup.
;;
;; This file keeps an older setup working.  It adds this checkout to
;; `tex-site-workbook-directories', defines M-x grh-workbook, and makes
;; the old names aliases of the new ones.

;;; Code:

(defconst grh-workbook-directory
  (expand-file-name "../" (file-name-directory (or load-file-name buffer-file-name)))
  "Directory of this checkout of the GRH workbook.")

;; Aliases made before tex-site-workbook loads keep values set under the
;; old names.
(dolist (name '("show-descriptions" "grader-config" "grader-instructions"
                "grader-setup-hook" "solutions-mode-hook"))
  (define-obsolete-variable-alias
    (intern (concat "grh-workbook-" name))
    (intern (concat "tex-site-workbook-" name))
    "0.2"))

(defvar tex-site-workbook-directories)
(defvar tex-site-workbook-directory)
(declare-function tex-site-workbook "tex-site-workbook")
(declare-function tex-site-workbook-solutions-mode "tex-site-workbook")

(unless (require 'tex-site-workbook nil t)
  (error "The GRH workbook needs tex-site-workbook.el, from the emacs/ \
directory of https://github.com/ultronozm/tex-site"))

(add-to-list 'tex-site-workbook-directories grh-workbook-directory)

;;;###autoload
(defun grh-workbook ()
  "Open the GRH workbook index."
  (interactive)
  (tex-site-workbook grh-workbook-directory))

;;;###autoload
(defun grh-workbook-solutions-mode (&optional arg)
  "Toggle `tex-site-workbook-solutions-mode' for the GRH workbook.
ARG is as for that mode."
  (interactive (list (or current-prefix-arg 'toggle)))
  (unless tex-site-workbook-directory
    (setq tex-site-workbook-directory grh-workbook-directory))
  (tex-site-workbook-solutions-mode arg))
(make-obsolete 'grh-workbook-solutions-mode
               'tex-site-workbook-solutions-mode "0.2")
(define-obsolete-variable-alias 'grh-workbook-solutions-mode
  'tex-site-workbook-solutions-mode "0.2")
(define-obsolete-variable-alias 'grh-workbook-solutions-mode-map
  'tex-site-workbook-solutions-mode-map "0.2")
(define-obsolete-variable-alias 'grh-workbook-command-map
  'tex-site-workbook-command-map "0.2")

(provide 'grh-workbook)
;;; grh-workbook.el ends here
