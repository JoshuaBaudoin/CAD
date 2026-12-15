;;; PC.lsp - pick the polar tracking angle from a drop-down list
;;; Load with APPLOAD (add to the Startup Suite to load in every drawing).
;;; Type PC: a small dialog opens with a drop-down of polar angles and an
;;; on/off box. Pick one and click OK.
;;; Rev 12/08/2026 b: drop-down dialog instead of cycling (Josh).
;;;   POLARANG is set without a "_." prefix (it is a system variable).
;;;   The dialog file is written to the Windows temp folder each time.

(setq *pc-items*
  '(("15   - all iso angles: 30s, 45s, 75 / 105" "15"   nil)
    ("22.5"                                       "22.5" nil)
    ("30   - iso"                                 "30"   nil)
    ("30 + 45 / 135 / 225 / 315"                  "30"   T)
    ("45"                                         "45"   nil)
    ("90   - ortho"                               "90"   nil)))

(defun pc-write-dcl (fn / f)
  (setq f (open fn "w"))
  (foreach l
    '("pc_polar : dialog {"
      "  label = \"Polar Tracking\";"
      "  : popup_list { key = \"ang\"; label = \"Increment angle:\"; width = 46; }"
      "  : toggle { key = \"on\"; label = \"Polar tracking on (F10)\"; }"
      "  ok_cancel;"
      "}")
    (write-line l f))
  (close f)
)

(defun c:PC (/ fn id res it oldecho on)
  (setq fn (strcat (getvar "TEMPPREFIX") "pc_polar.dcl"))
  (pc-write-dcl fn)
  (setq id (load_dialog fn))
  (if (or (< id 0) (not (new_dialog "pc_polar" id)))
    (princ "\nPC: could not open the dialog.")
    (progn
      (start_list "ang")
      (mapcar 'add_list (mapcar 'car *pc-items*))
      (end_list)
      (if (not *pc-idx*) (setq *pc-idx* 2))          ; first time: 30
      (set_tile "ang" (itoa *pc-idx*))
      (set_tile "on" (if (= 8 (logand (getvar "AUTOSNAP") 8)) "1" "0"))
      (action_tile "accept"
        "(setq *pc-idx* (atoi (get_tile \"ang\")) *pc-on* (get_tile \"on\")) (done_dialog 1)")
      (setq res (start_dialog))
      (unload_dialog id)
      (if (= res 1)
        (progn
          (setq it (nth *pc-idx* *pc-items*))
          (setq oldecho (getvar "CMDECHO"))
          (setvar "CMDECHO" 0)
          (command "POLARANG" (cadr it))
          (setvar "CMDECHO" oldecho)
          (if (caddr it)
            (progn                                    ; extra 45-degree angles on
              (setvar "POLARADDANG" "45;135;225;315")
              (setvar "POLARMODE" (logior (getvar "POLARMODE") 4)))
            (setvar "POLARMODE" (logand (getvar "POLARMODE") (~ 4))))  ; extras off
          (if (= *pc-on* "1")
            (setvar "AUTOSNAP" (logior (getvar "AUTOSNAP") 8))
            (setvar "AUTOSNAP" (logand (getvar "AUTOSNAP") (~ 8))))
          (princ (strcat "\nPolar: " (car it)
                         (if (= *pc-on* "1") "  (on)" "  (off)")))
        )
      )
    )
  )
  (princ)
)

(princ "\nPC.lsp loaded - type PC to pick the polar tracking angle.")
(princ)
