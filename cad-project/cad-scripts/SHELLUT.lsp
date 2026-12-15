;;; ===========================================================================
;;; SHELLUT.lsp  -  TEAM shell rollout drawings: course breaks + UT dots
;;;
;;; For Josh's Vertical_Vessel_-_Internal_Shell_v2r1 template.
;;;
;;; Command SHELLUT:
;;;   1. Rollout corners (Enter = template rollout 1.259,0.931 to 8.459,6.537).
;;;   2. Number of courses on this sheet (1-8).
;;;   3. Course heights:
;;;      Equal   - all courses the same: enter the height of EACH course
;;;                (e.g. 8'); overall = courses x height.
;;;      Various - courses of different sizes: enter every course height,
;;;                bottom course first (e.g. course 1 = 4', course 2 = 8');
;;;                overall = sum; course breaks are spaced in proportion.
;;;      - Equal, 2-8 courses: the matching course-break layout is copied from
;;;        the examples outside the border (the dimension sets beside the GRAY
;;;        lines) onto the left of the rollout, and its text is set to the real
;;;        heights ("COURSE 1\P15'", overall "30'").
;;;      - Each (or 1 course): course dimensions are drawn with DIMLINEAR in
;;;        the same place, same text format.
;;;      The course dimensions already on the left of the rollout are replaced.
;;;   4. A LINE is drawn across the full rollout width at every course break.
;;;   5. UT readings, one overall layout from the bottom of the shell on
;;;      this sheet (not per course): first reading 1" up from the bottom,
;;;      then every <spacing> (6", 1', 2', 1'-6" ...) measured from the Bottom
;;;      (1", 1', 2' ...) or from the Oneinch point (1", 1'-1", 2'-1" ...), and
;;;      the last band at the total height minus 1" (32' overall -> 31'-11").
;;;      Dots never sit on a weld seam: a reading that lands on (or right at)
;;;      a course break is moved just above it (just below the top edge),
;;;      keeping its measurement label; later readings stay on their regular
;;;      positions. Dots go on every circumferential location (start angle +
;;;      step, default 0 deg every 45 deg). The rollout is split at 0 deg, so a
;;;      0 deg reading is drawn as half a dot on BOTH edges. Labels ("- 1"",
;;;      "- 2'-1"" ...) are placed once per band, outside the rollout on the
;;;      right, centered on the dots.
;;;      OR choose Tmb (top / middle / bottom) instead of feet: one band 1"
;;;      above the bottom, one at mid-height and one 1" below the top, either
;;;      for Each course or for the Overall shell on this sheet. Labels read
;;;      "- TOP", "- MIDDLE", "- BOTTOM" (same seam clearance rules apply).
;;;      Pick any 1, 2 or all 3 of the locations (T, M, B, TB, TMB ...).
;;;   Course height 0 = heights not known: course breaks are spaced evenly,
;;;      NO course / overall dimensions are put on the left, and the readings
;;;      are Top/Middle/Bottom (feet spacing needs real heights). The top and
;;;      bottom rows then sit just off the seams.
;;;   The UT legend (dot + "= UT INSPECTION LOCATION") is placed at the bottom
;;;      right of the drawing area (11x17 border spot; under the rollout's right
;;;      corner on the v2r1 template). Copied in from the notes if missing.
;;;   Rerunning SHELLUT replaces everything it drew before (tagged "SHELLUT").
;;;
;;; Box (type B at the first prompt, or command SHELLUTBOX) - added 12/02/2026:
;;;   pick a box anywhere (a course above / below the others, part of a
;;;   course ...) and answer the reading options for that box only: shell
;;;   height inside the box, layout Feet / Tmb / Grid, spacing, Bottom /
;;;   Oneinch, degrees at the box's left and right edges, first location,
;;;   degrees between, and an optional HIDDEN2 outline. Readings are measured
;;;   from the bottom of the box, labels go right of the box. Nothing outside
;;;   the box changes, a normal SHELLUT run never erases box readings, and a
;;;   new box only replaces an earlier box it overlaps, so each course can
;;;   have its own grid on the same drawing.
;;;   Tmb in a box (rev. 12/09/2026): TOP / MIDDLE / BOTTOM (any 1, 2 or all 3)
;;;   for Each course inside the box or for the Whole box. Each course = the
;;;   box is split at every horizontal course line (weld seam) that crosses
;;;   it - SHELLUT course breaks or course lines already drawn on the sheet -
;;;   and each piece gets its own top / middle / bottom readings. If no course
;;;   line crosses the box, the whole box is one course. Dots stay 0.037 off
;;;   the box edges and every course line inside the box.
;;; SHELLUTBOXCLEAR - erase one box's readings (pick inside it) or all boxes.
;;; SHELLUTCLEAR - erase everything SHELLUT drew (boxes included).
;;; Load with APPLOAD (or the Startup Suite).
;;; ===========================================================================

(vl-load-com)

(setq *sut-app* "SHELLUT"
      *sut-grid-app* "SHELLUTGRID"      ; picked 5-point grids (kept by normal runs)
      *sut-box-app* "SHELLUTBOX"        ; Box runs: UT readings in one picked box (kept by normal runs)
      *sut-cur-app* "SHELLUT"           ; app the drawing helpers tag with (Box runs switch it)
      *sut-boxxd* nil                   ; box corners stored on every Box item
      *sut-dot-r* 0.0258094539038005
      *sut-txt-h* 0.065
      *sut-dot-layer* "UT & NOZZLES"
      *sut-txt-layer* "0"
      *sut-def-ll* '(1.259 0.931 0.0)
      *sut-def-ur* '(8.459 6.537 0.0)
      *sut-clear* 0.037      ; min distance from a dot center to a weld seam / rollout edge
      *sut-lbl-dx* 0.027     ; label distance right of the rollout's right edge
      *sut-lbl-dy* 0.0121)   ; label vertical offset so it reads centered on the dot

;;; ---------------------------------------------------------------- helpers
(defun sut:str-replace (new old s / i)
  (while (setq i (vl-string-search old s))
    (setq s (strcat (substr s 1 i) new (substr s (+ i 1 (strlen old))))))
  s)

(defun sut:num (s / sp a b)
  (setq s (vl-string-trim " " s))
  (cond
    ((= s "") 0.0)
    ((vl-string-search "/" s)
     (if (setq sp (vl-string-search " " s))
       (+ (atof (substr s 1 sp)) (sut:num (substr s (+ sp 2))))
       (progn (setq a (atof (substr s 1 (vl-string-search "/" s)))
                    b (atof (substr s (+ 2 (vl-string-search "/" s)))))
              (if (> b 0) (/ a b) 0.0))))
    (t (atof s))))

(defun sut:parse-ft (s / i ft in)
  ;; "30'"  "7'-6""  "7'6"  "90""  "7.5"(feet)  -> feet or nil
  (if s
    (progn
      (setq s (vl-string-trim " " s))
      (cond
        ((setq i (vl-string-search "'" s))
         (setq ft (atof (substr s 1 i))
               in (sut:str-replace "" "\"" (vl-string-left-trim "- " (substr s (+ i 2)))))
         (if (or (> ft 0) (> (sut:num in) 0)) (+ ft (/ (sut:num in) 12.0))))
        ((vl-string-search "\"" s)
         (setq in (sut:num (sut:str-replace "" "\"" s)))
         (if (> in 0) (/ in 12.0)))
        ((> (atof s) 0) (atof s))))))

(defun sut:fmt (ft / in)
  ;; feet -> 1"   1'   1'-6"  (nearest 1/4")
  (setq in (* 12.0 ft))
  (cond
    ((equal (rem in 12.0) 0.0 1e-6) (strcat (itoa (fix (+ (/ in 12.0) 1e-6))) "'"))
    ((< in 12.0) (strcat (rtos in 2 (if (equal in (fix (+ in 1e-6)) 1e-6) 0 2)) "\""))
    (t (rtos in 4 2))))

(defun sut:get (key def / v) (if (setq v (vlax-ldata-get "SHELLUT" key)) v def))
(defun sut:put (key v) (vlax-ldata-put "SHELLUT" key v))

(defun sut:xd (tag) (sut:xda *sut-cur-app* tag))
(defun sut:xda (app tag)
  ;; Box items also carry their box corners (1040 x1 y1 x2 y2)
  (list (list -3 (append (list app (cons 1000 tag))
                         (if (= app *sut-box-app*) *sut-boxxd*)))))

(defun sut:tag (ename / ed)
  ;; add the SHELLUT xdata tag to an existing entity
  (setq ed (entget ename))
  (entmod (append ed (sut:xd "DIM"))))

(defun sut:clear () (sut:clear-app *sut-app*))
(defun sut:clear-app (app / ss i)
  (if (setq ss (ssget "_X" (list (list -3 (list app)))))
    (progn (setq i 0)
           (while (< i (sslength ss)) (entdel (ssname ss i)) (setq i (1+ i))))))

(defun sut:height (s)
  ;; feet, 0.0 for "0" / 0' / 0", or nil if unreadable
  (if (and s (= (sut:num (sut:str-replace "" "'" (sut:str-replace "" "\"" (sut:str-replace "" "-" s)))) 0.0)
           (wcmatch (vl-string-trim " " s) "0*"))
    0.0
    (sut:parse-ft s)))

(defun sut:getstr (msg def / s)
  (setq s (getstring T (strcat msg " <" def ">: ")))
  (if (= s "") def s))

;;; ---------------------------------------------------------------- drawing
(defun sut:dot (pt) (sut:dotx pt *sut-cur-app*))
;;; dot tagged with the given app (SHELLUT, or SHELLUTGRID for picked grids)
(defun sut:dotx (pt app / x y r)
  (setq x (car pt) y (cadr pt) r *sut-dot-r*)
  (entmakex (append (list '(0 . "CIRCLE") (cons 8 *sut-dot-layer*) (list 10 x y 0.0) (cons 40 r))
                    (sut:xda app "DOT")))
  (entmakex (append
              (list '(0 . "HATCH") '(100 . "AcDbEntity") (cons 8 *sut-dot-layer*)
                    '(100 . "AcDbHatch") '(10 0.0 0.0 0.0) '(210 0.0 0.0 1.0)
                    '(2 . "SOLID") '(70 . 1) '(71 . 0) '(91 . 1)
                    '(92 . 3) '(72 . 1) '(73 . 1) '(93 . 2)
                    (list 10 (+ x r) y) '(42 . 1.0)
                    (list 10 (- x r) y) '(42 . 1.0)
                    '(97 . 0) '(75 . 0) '(76 . 1) '(98 . 1) (list 10 x y))
              (sut:xda app "FILL"))))

(defun sut:half-dot (pt side / x y r b)
  ;; side "R": right half (sits on the 0 deg LEFT edge, inside the rollout)
  ;; side "L": left half  (sits on the 360 deg RIGHT edge, inside the rollout)
  (setq x (car pt) y (cadr pt) r *sut-dot-r*)
  (entmakex (append (list '(0 . "ARC") (cons 8 *sut-dot-layer*) (list 10 x y 0.0) (cons 40 r)
                          (cons 50 (if (= side "R") (* 1.5 pi) (* 0.5 pi)))
                          (cons 51 (if (= side "R") (* 0.5 pi) (* 1.5 pi))))
                    (sut:xd "DOT")))
  (setq b (if (= side "R") (list (list 10 x (- y r)) (list 10 x (+ y r)))
                           (list (list 10 x (+ y r)) (list 10 x (- y r)))))
  (entmakex (append
              (list '(0 . "HATCH") '(100 . "AcDbEntity") (cons 8 *sut-dot-layer*)
                    '(100 . "AcDbHatch") '(10 0.0 0.0 0.0) '(210 0.0 0.0 1.0)
                    '(2 . "SOLID") '(70 . 1) '(71 . 0) '(91 . 1)
                    '(92 . 3) '(72 . 1) '(73 . 1) '(93 . 2)
                    (car b) '(42 . 1.0) (cadr b) '(42 . 0.0)
                    '(97 . 0) '(75 . 0) '(76 . 1) '(98 . 1)
                    (list 10 (if (= side "R") (+ x (* 0.5 r)) (- x (* 0.5 r))) y))
              (sut:xd "FILL"))))

(defun sut:label (x y s)
  ;; labels go outside the rollout on the RIGHT, vertically centered on the dot
  ;; (+0.0116 = MTEXT middle offset, matches Josh's v2r1 TEST example)
  (entmakex (append (list '(0 . "MTEXT") '(100 . "AcDbEntity") (cons 8 *sut-txt-layer*)
                          '(100 . "AcDbMText") (list 10 x (+ y *sut-lbl-dy*) 0.0)
                          (cons 40 *sut-txt-h*) '(71 . 4) '(72 . 5) (cons 1 (strcat "- " s))
                          '(7 . "ROMANS"))
                    (sut:xd "LABEL"))))

(defun sut:hline (x1 x2 y)
  (entmakex (append (list '(0 . "LINE") '(8 . "0") (list 10 x1 y 0.0) (list 11 x2 y 0.0))
                    (sut:xd "BREAK"))))

;;; ---------------------------------------------------------------- dimensions
(defun sut:dimx (e) (car (cdr (assoc 10 (entget e)))))
(defun sut:dimy-lo (e / ed) (setq ed (entget e)) (min (caddr (assoc 13 ed)) (caddr (assoc 14 ed))))
(defun sut:dimy-hi (e / ed) (setq ed (entget e)) (max (caddr (assoc 13 ed)) (caddr (assoc 14 ed))))
(defun sut:override (e) (cdr (assoc 1 (entget e))))

(defun sut:dims-in (x1 x2 y1 y2 / ss i e out)
  ;; DIMENSION entities whose dimension line x is in [x1,x2] and measured span in [y1,y2]
  (if (setq ss (ssget "_X" '((0 . "DIMENSION"))))
    (progn (setq i 0)
           (while (< i (sslength ss))
             (setq e (ssname ss i) i (1+ i))
             (if (and (<= x1 (sut:dimx e) x2)
                      (>= (sut:dimy-lo e) (- y1 0.02)) (<= (sut:dimy-hi e) (+ y2 0.02)))
               (setq out (cons e out))))))
  out)

(defun sut:course-dim-p (e / s) (and (setq s (sut:override e)) (wcmatch (strcase s) "*COURSE*")))

(defun sut:find-layout (n ll ur / h ss i e ed p1 p2 gx gb dims cnt found)
  ;; GRAY vertical example lines outside the rollout, same height as the rollout,
  ;; with exactly n COURSE dimensions beside them.
  (setq h (- (cadr ur) (cadr ll)))
  (if (setq ss (ssget "_X" '((0 . "LINE") (8 . "GRAY"))))
    (progn (setq i 0)
           (while (and (not found) (< i (sslength ss)))
             (setq e (ssname ss i) i (1+ i) ed (entget e)
                   p1 (cdr (assoc 10 ed)) p2 (cdr (assoc 11 ed)))
             (if (and (equal (car p1) (car p2) 1e-4)
                      (equal (abs (- (cadr p1) (cadr p2))) h 0.01)
                      (or (> (car p1) (+ (car ur) 0.5)) (< (car p1) (- (car ll) 1.5))))
               (progn
                 (setq gx (car p1) gb (min (cadr p1) (cadr p2))
                       dims (sut:dims-in (- gx 1.0) (- gx 0.1) gb (+ gb h))
                       cnt (length (vl-remove-if-not 'sut:course-dim-p dims)))
                 (if (= cnt n) (setq found (list gx gb dims))))))))
  found)

(defun sut:set-text (e s)
  (vla-put-TextOverride (vlax-ename->vla-object e) s))

;; all dimension text is 0.0625 high (absolute \H, not a scale factor)
(defun sut:course-text (k ft) (strcat "{\\H0.0625;COURSE " (itoa k) "\\P" (sut:fmt ft) "}"))
(defun sut:total-text (ft) (strcat "{\\H0.0625;" (sut:fmt ft) "}"))

(defun sut:copy-layout (lay ll heights total / gx gb dims dx dy obj new cdims k)
  (setq gx (car lay) gb (cadr lay) dims (caddr lay)
        dx (- (car ll) gx) dy (- (cadr ll) gb))
  (foreach e dims
    (setq obj (vlax-ename->vla-object e)
          new (vla-copy obj))
    (vla-move new (vlax-3d-point 0 0 0) (vlax-3d-point dx dy 0))
    (setq new (vlax-vla-object->ename new))
    (sut:tag new)
    (if (sut:course-dim-p new)
      (setq cdims (cons new cdims))
      (sut:set-text new (sut:total-text total))))
  ;; course dims bottom-up -> COURSE 1..n with the real heights
  (setq cdims (vl-sort cdims '(lambda (a b) (< (sut:dimy-lo a) (sut:dimy-lo b)))) k 0)
  (foreach e cdims
    (sut:set-text e (sut:course-text (1+ k) (nth k heights)))
    (setq k (1+ k))))

(defun sut:draw-dims (ll ur ys heights total / x k os e)
  ;; Unequal courses (or 1 course): DIMLINEAR course dims at the template
  ;; positions (course dims 0.415 left of the rollout, overall 0.877 left),
  ;; break positions proportional to each course height. Text is set as an
  ;; override afterwards so the 0.0625 height / stacked lines come out right.
  (setq os (getvar "OSMODE")) (setvar "OSMODE" 0)
  (setq x (- (car ll) 0.415) k 0)
  (repeat (length heights)
    (command "_.DIMLINEAR" "_non" (list (car ll) (nth k ys)) "_non" (list (car ll) (nth (1+ k) ys))
             "_non" (list x (/ (+ (nth k ys) (nth (1+ k) ys)) 2.0)))
    (setq e (entlast))
    (sut:set-text e (sut:course-text (1+ k) (nth k heights)))
    (sut:tag e)
    (setq k (1+ k)))
  (command "_.DIMLINEAR" "_non" (list (car ll) (cadr ll)) "_non" (list (car ll) (cadr ur))
           "_non" (list (- (car ll) 0.877) (/ (+ (cadr ll) (cadr ur)) 2.0)))
  (setq e (entlast))
  (sut:set-text e (sut:total-text total))
  (sut:tag e)
  (setvar "OSMODE" os))

;;; ---------------------------------------------------------------- legend
;;; The UT legend (dot + "= UT INSPECTION LOCATION") goes to the bottom right of
;;; the drawing area, as in Josh's 22-0018_Shell_Dwg8_Legend: dot 1.635 in from
;;; the border's right edge, 0.141 above the title block line. Drawings without a
;;; BORDER polyline (e.g. the v2r1 shell template) use FALLBACK instead.
;;; If no legend sits inside the border, one is copied in from the notes outside,
;;; and if the drawing has none at all, a new one is drawn (dot + text, 0.065).
(setq *sut-leg-dx* -1.6350 *sut-leg-dy* 0.1409)

(defun sut:bbox (e / o mn mx)
  (setq o (vlax-ename->vla-object e))
  (vla-getboundingbox o 'mn 'mx)
  (list (vlax-safearray->list mn) (vlax-safearray->list mx)))

(defun sut:mid (bb)
  (list (/ (+ (car (car bb)) (car (cadr bb))) 2.0) (/ (+ (cadr (car bb)) (cadr (cadr bb))) 2.0)))

(defun sut:border ( / ss i e bb a best ba)
  ;; largest closed polyline on layer BORDER -> (minpt maxpt), or nil
  (if (setq ss (ssget "_X" '((0 . "LWPOLYLINE") (8 . "BORDER") (70 . 1))))
    (progn (setq i 0)
      (while (< i (sslength ss))
        (setq e (ssname ss i) i (1+ i) bb (sut:bbox e)
              a (* (- (car (cadr bb)) (car (car bb))) (- (cadr (cadr bb)) (cadr (car bb)))))
        (if (and (> a 10.0) (or (not ba) (> a ba))) (setq best bb ba a)))))
  best)

(defun sut:tb-top (brd / ss i e bb y w)
  ;; the full-width horizontal BORDER line above the title block
  (setq w (- (car (cadr brd)) (car (car brd))))
  (if (setq ss (ssget "_X" '((0 . "LWPOLYLINE,LINE") (8 . "BORDER"))))
    (progn (setq i 0)
      (while (< i (sslength ss))
        (setq e (ssname ss i) i (1+ i) bb (sut:bbox e))
        (if (and (< (- (cadr (cadr bb)) (cadr (car bb))) 0.02)
                 (> (- (car (cadr bb)) (car (car bb))) (* 0.95 w))
                 (> (cadr (car bb)) (+ (cadr (car brd)) 0.05))
                 (< (cadr (car bb)) (+ (cadr (car brd)) 1.5))
                 (or (not y) (< (cadr (car bb)) y)))
          (setq y (cadr (car bb)))))))
  (if y y (+ (cadr (car brd)) 0.465)))

(defun sut:own-p (e) (assoc -3 (entget e (list *sut-app* *sut-grid-app* *sut-box-app*))))

(defun sut:legend-text (inside-fn / ss i e mid best bd)
  ;; legend text (not OBSTRUCTED) for which (inside-fn mid) is true; nil if none
  (if (setq ss (ssget "_X" '((0 . "TEXT,MTEXT") (1 . "*UT INSPECTION LOCATION*"))))
    (progn (setq i 0)
      (while (< i (sslength ss))
        (setq e (ssname ss i) i (1+ i) mid (sut:mid (sut:bbox e)))
        (if (and (not best)
                 (not (wcmatch (strcase (cdr (assoc 1 (entget e)))) "*OBSTRUCT*"))
                 (inside-fn mid))
          (setq best e)))))
  best)

(defun sut:legend-parts (txt / bb tl ss i e c bd dd dot hat)
  ;; (text dot fill) - dot = small UT circle just left of the text
  (setq bb (sut:bbox txt) tl (list (car (car bb)) (cadr (sut:mid bb))))
  (if (setq ss (ssget "_X" (list '(0 . "CIRCLE") (cons 8 *sut-dot-layer*))))
    (progn (setq i 0)
      (while (< i (sslength ss))
        (setq e (ssname ss i) i (1+ i) c (cdr (assoc 10 (entget e))))
        (if (and (< (cdr (assoc 40 (entget e))) 0.05)
                 (< (abs (- (cadr c) (cadr tl))) 0.08)
                 (< 0.0 (- (car tl) (car c)) 0.35)
                 (not (sut:own-p e)))
          (progn (setq dd (- (car tl) (car c)))
                 (if (or (not bd) (< dd bd)) (setq dot e bd dd)))))))
  (if dot
    (progn
      (setq c (cdr (assoc 10 (entget dot))))
      (if (setq ss (ssget "_X" (list '(0 . "HATCH") '(2 . "SOLID") (cons 8 *sut-dot-layer*))))
        (progn (setq i 0)
          (while (< i (sslength ss))
            (setq e (ssname ss i) i (1+ i))
            (if (and (not hat) (< (distance (sut:mid (sut:bbox e)) (list (car c) (cadr c))) 0.01))
              (setq hat e)))))))
  (list txt dot hat))

(defun sut:place-legend (fallback-tgt fallback-in / brd tgt in parts txt dot ref p objs)
  (setq brd (sut:border))
  (if brd
    (setq tgt (list (+ (car (cadr brd)) *sut-leg-dx*) (+ (sut:tb-top brd) *sut-leg-dy*))
          in (lambda (m) (and (< (car (car brd)) (car m) (car (cadr brd)))
                              (< (cadr (car brd)) (cadr m) (cadr (cadr brd))))))
    (setq tgt fallback-tgt in fallback-in))
  (if tgt
    (progn
      (if (setq txt (sut:legend-text in))
        (setq parts (sut:legend-parts txt))
        ;; none inside: copy the one from the notes outside the border
        (if (setq txt (sut:legend-text '(lambda (m) T)))
          (setq parts (mapcar '(lambda (e) (if e (vlax-vla-object->ename
                                                   (vla-copy (vlax-ename->vla-object e)))))
                              (sut:legend-parts txt)))))
      (if (not parts)
        ;; no legend anywhere in the drawing: draw one
        (progn
          (sut:dot tgt)
          (entmakex (append (list '(0 . "TEXT") '(100 . "AcDbEntity") '(8 . "0") '(100 . "AcDbText")
                                  (list 10 (+ (car tgt) 0.0746) (- (cadr tgt) 0.0289) 0.0)
                                  '(40 . 0.065) '(1 . "= UT INSPECTION LOCATION") '(7 . "ROMANS")
                                  '(72 . 1)
                                  (list 11 (+ (car tgt) 0.7741) (- (cadr tgt) 0.0289) 0.0)
                                  '(100 . "AcDbText") '(73 . 0))
                            (sut:xd "LEGEND")))))
      (if parts
        (progn
          (setq txt (car parts) dot (cadr parts))
          (setq ref (if dot (cdr (assoc 10 (entget dot)))
                      (list (- (car (car (sut:bbox txt))) 0.0746) (cadr (sut:mid (sut:bbox txt))))))
          (setq p (list (- (car tgt) (car ref)) (- (cadr tgt) (cadr ref))))
          (if (not dot) (sut:dot tgt))          ; legend text without its dot: add the dot
          (if (> (distance '(0 0) p) 1e-6)
            (foreach e (vl-remove nil parts)
              (vla-move (vlax-ename->vla-object e) (vlax-3d-point 0 0 0)
                        (vlax-3d-point (car p) (cadr p) 0)))))))))

;;; ---------------------------------------------------------------- command
;;; SHELLUT: first prompt takes the rollout corner, or B for a Box run
(defun c:SHELLUT ( / p)
  (regapp *sut-app*) (regapp *sut-grid-app*) (regapp *sut-box-app*)
  (setq *sut-cur-app* *sut-app* *sut-boxxd* nil)
  (initget "Box")
  (setq p (getpoint (strcat "\nLower-left corner of rollout or [Box (UT readings in one box only)] <"
                            (rtos (car (sut:get "LL" *sut-def-ll*)) 2 3) ","
                            (rtos (cadr (sut:get "LL" *sut-def-ll*)) 2 3) ">: ")))
  (if (= p "Box") (sut:box-run) (sut:main p))
  (princ))

;;; the original SHELLUT run (whole rollout); ll = picked corner or nil
(defun sut:main (ll / ur n mode total heights k s h ys y lay old sp spstr from
                     a0 da ang xs x one d dists cb ch ct y0 drawscale wid pat tmb base nodim rows grid p1 p2)
  ;; 1. rollout
  (if (not ll) (setq ll (sut:get "LL" *sut-def-ll*)))
  (setq ur (getcorner ll (strcat "\nUpper-right corner of rollout <" (rtos (car (sut:get "UR" *sut-def-ur*)) 2 3) ","
                                 (rtos (cadr (sut:get "UR" *sut-def-ur*)) 2 3) ">: ")))
  (if (not ur) (setq ur (sut:get "UR" *sut-def-ur*)))
  (sut:put "LL" ll) (sut:put "UR" ur)
  (setq wid (- (car ur) (car ll)))
  ;; 2. courses
  (initget 7)
  (setq n (getint "\nNumber of courses (course breaks) on this sheet (1-8): "))
  (if (> n 8) (progn (princ "\nMax 8 courses.") (exit)))
  ;; 3. heights
  (initget "Equal Various")
  (setq mode (getkword (strcat "\nCourse heights [Equal/Various] <" (sut:get "MODE" "Equal") ">: ")))
  (if (not mode) (setq mode (sut:get "MODE" "Equal")))
  (sut:put "MODE" mode)
  (if (= mode "Equal")
    (progn
      (setq h (sut:height (sut:getstr "\nHeight of EACH course (e.g. 8', 0 = not known / no dimensions)" (sut:fmt (sut:get "COURSEH" 8.0)))))
      (if (not h) (progn (princ "\nCould not read the height.") (exit)))
      (sut:put "COURSEH" h)
      (setq heights nil)
      (repeat n (setq heights (cons h heights)))
      (setq total (* n h)))
    (progn
      (setq k 1 heights nil)
      (repeat n
        (setq h (sut:height (getstring T (strcat "\nHeight of course " (itoa k)
                                                 (if (= k 1) " (bottom course)" "") " (e.g. 4', 8', 9'-7 5/8\", 0 = not known): "))))
        (if (not h) (progn (princ "\nCould not read the height.") (exit)))
        (setq heights (append heights (list h)) k (1+ k)))
      (setq total (apply '+ heights))))
  ;; height 0 = not known: even spacing, no dimensions, Top/Middle/Bottom readings
  (setq nodim (or (<= total 0.0) (member 0.0 heights)))
  (if nodim
    (progn (setq heights nil) (repeat n (setq heights (cons 1.0 heights))) (setq total (float n))))
  (sut:put "TOTAL" total)
  ;; break y values (drawing units), bottom to top, proportional to the heights
  (setq ys (list (cadr ll)) y (cadr ll))
  (foreach h heights
    (setq y (+ y (* (- (cadr ur) (cadr ll)) (/ h total))) ys (append ys (list y))))
  ;; 5. reading settings (ask before drawing anything)
  (if nodim
    (progn
      (princ "\nNo course heights: readings are Top/Middle/Bottom or a 5-point Grid.")
      (initget "Tmb Grid")
      (setq pat (getkword (strcat "\nUT reading layout [Tmb (top-middle-bottom)/Grid (5-point)] <"
                                  (if (= (sut:get "PATTERN" "Feet") "Grid") "Grid" "Tmb") ">: ")))
      (if (not pat) (setq pat (if (= (sut:get "PATTERN" "Feet") "Grid") "Grid" "Tmb"))))
    (progn
      (initget "Feet Tmb Grid")
      (setq pat (getkword (strcat "\nUT reading layout [Feet/Tmb (top-middle-bottom)/Grid (5-point)] <" (sut:get "PATTERN" "Feet") ">: ")))
      (if (not pat) (setq pat (sut:get "PATTERN" "Feet")))))
  (if (= pat "Grid")
    (progn
      (initget "Each Pick")
      (setq grid (getkword (strcat "\n5-point grid in [Each course/Pick areas] <" (sut:get "GRID" "Each") ">: ")))
      (if (not grid) (setq grid (sut:get "GRID" "Each")))
      (sut:put "GRID" grid)))
  ;; Pick areas = add-only: nothing already drawn is erased (course dots,
  ;; dims and earlier grids stay), and the layout default is left as it was.
  (if (and (= pat "Grid") (= grid "Pick"))
    (sut:pick-grids)
  (progn
  (sut:put "PATTERN" pat)
  (if (= pat "Grid")
    (setq sp (sut:get "SPACING" 1.0) from (sut:get "FROM" "B"))
  (if (= pat "Tmb")
    (progn
      (initget "Each Overall")
      (setq tmb (getkword (strcat "\nTop/middle/bottom for [Each course/Overall shell] <" (sut:get "TMB" "Each") ">: ")))
      (if (not tmb) (setq tmb (sut:get "TMB" "Each")))
      (sut:put "TMB" tmb)
      (setq rows "")
      (while (= rows "")
        (setq rows (strcase (sut:getstr "\nLocations to use: T=top M=middle B=bottom, any 1, 2 or all 3 (e.g. T, TB, TMB)"
                                        (sut:get "ROWS" "TMB"))))
        (if (not (wcmatch rows "*[TMB]*"))
          (progn (princ "\nEnter T, M and/or B.") (setq rows ""))))
      (sut:put "ROWS" rows)
      (setq sp (sut:get "SPACING" 1.0) from (sut:get "FROM" "B")))
    (progn
      (setq spstr (sut:getstr "\nSpacing between readings (e.g. 6\", 1', 2', 1'-6\")" (sut:fmt (sut:get "SPACING" 1.0))))
      (setq sp (sut:parse-ft spstr))
      (if (not sp) (progn (princ "\nCould not read the spacing.") (exit)))
      (princ "\n  Bottom = 1\", 1', 2' ...    Oneinch = 1\", 1'-1\", 2'-1\" ...")
      (initget "Bottom Oneinch")
      (setq from (getkword (strcat "\nMeasure spacing from [Bottom/Oneinch] <"
                                   (if (= (sut:get "FROM" "B") "1") "Oneinch" "Bottom") ">: ")))
      (setq from (cond ((= from "Oneinch") "1") ((= from "Bottom") "B") (t (sut:get "FROM" "B")))))))
  (if (= pat "Grid")
    (setq a0 (sut:get "A0" 0.0) da (sut:get "DA" 45.0))
    (progn
      (setq a0 (getreal (strcat "\nFirst reading location in degrees <" (rtos (sut:get "A0" 0.0) 2 0) ">: ")))
      (if (not a0) (setq a0 (sut:get "A0" 0.0)))
      (initget 6)
      (setq da (getreal (strcat "\nDegrees between reading locations <" (rtos (sut:get "DA" 45.0) 2 0) ">: ")))
      (if (not da) (setq da (sut:get "DA" 45.0)))))
  (sut:put "SPACING" sp) (sut:put "FROM" from) (sut:put "A0" a0) (sut:put "DA" da)
  ;; ---- draw
  (command "_.UNDO" "_BE")
  (sut:clear)
  ;; old course dims on the left of the rollout (e.g. the template's 2-course set)
  (foreach e (sut:dims-in (- (car ll) 1.2) (- (car ll) 0.05) (cadr ll) (cadr ur)) (entdel e))
  ;; course dimensions
  (cond
    (nodim nil)                                   ; heights not known: no dimensions
    ((and (= mode "Equal") (> n 1) (setq lay (sut:find-layout n ll ur)))
     (sut:copy-layout lay ll heights total))
    (t (sut:draw-dims ll ur ys heights total)))
  ;; course break lines (inside breaks only; top/bottom are the rollout edges)
  (setq k 1)
  (repeat (1- n) (sut:hline (car ll) (car ur) (nth k ys)) (setq k (1+ k)))
  (if (= pat "Grid")
    ;; 5-point grid: a dot 0.1 in from each corner of the area and one dead
    ;; center, no labels (each course panel, or areas picked on the drawing)
    (if (= grid "Each")
      (progn (setq k 0)
        (repeat n
          (sut:grid5 (list (car ll) (nth k ys)) (list (car ur) (nth (1+ k) ys)))
          (setq k (1+ k))))
      nil)
    (progn
  ;; circumferential positions
  (setq a0 (rem a0 360.0)) (if (< a0 0) (setq a0 (+ a0 360.0)))
  (setq xs nil ang a0)
  (while (< ang (- 360.0 1e-6))
    (setq xs (append xs (list (+ (car ll) (* wid (/ ang 360.0))))) ang (+ ang da)))
  ;; readings = one overall layout from the bottom of the shell on this sheet:
  ;; 1", then every <sp> (from the bottom or from the 1" point), and the last
  ;; band at the total height minus 1".
  ;; dists = list of (feet-from-bottom . label)
  (setq one (if nodim
              (* 0.06 (/ total (- (cadr ur) (cadr ll))))   ; just off the seam (0.06 drawing units)
              (/ 1.0 12.0)))
  (if (= pat "Tmb")
    (progn
      (setq dists nil base 0.0)
      (foreach h (if (= tmb "Each") heights (list total))
        (setq dists (append dists
                            (if (vl-string-search "B" rows) (list (cons (+ base one) "BOTTOM")))
                            (if (vl-string-search "M" rows) (list (cons (+ base (/ h 2.0)) "MIDDLE")))
                            (if (vl-string-search "T" rows) (list (cons (+ base h (- one)) "TOP"))))
              base (+ base h))))
    (progn
      (setq dists (list one)
            d (if (= from "1") (+ one sp) sp))
      (while (< d (- total one 1e-6))
        (if (> d (+ one 1e-6)) (setq dists (cons d dists)))
        (setq d (+ d sp)))
      (setq dists (mapcar '(lambda (v) (cons v (sut:fmt v))) (reverse (cons (- total one) dists))))))
  (foreach dl dists
    (setq d (car dl))
    ;; true position, then keep the dot off weld seams / rollout edges:
    ;; a reading on (or within *sut-clear* of) a course break moves just above
    ;; it; at the top edge it moves just below. The label keeps the measurement;
    ;; the following readings stay on their regular positions.
    (setq y0 (+ (cadr ll) (* (- (cadr ur) (cadr ll)) (/ d total))))
    (foreach sy ys
      (if (< (abs (- y0 sy)) *sut-clear*)
        (setq y0 (if (or (equal sy (cadr ur) 1e-6) (and (= pat "Tmb") (= (cdr dl) "TOP")))
                     (- sy *sut-clear*) (+ sy *sut-clear*)))))
    ;; rollout is split at 0 deg: a 0 deg reading is drawn as half a dot on
    ;; each edge (right half on the left edge, left half on the right edge)
    (foreach x xs
      (if (equal x (car ll) 1e-6)
        (progn (sut:half-dot (list (car ll) y0) "R") (sut:half-dot (list (car ur) y0) "L"))
        (sut:dot (list x y0))))
    (sut:label (+ (car ur) *sut-lbl-dx*) y0 (cdr dl)))
    ))
  ;; legend: border corner (11x17 style) or, with no BORDER polyline, under the
  ;; rollout's right corner as in the v2r1 template (dot 0.537 in, 0.334 below)
  (sut:place-legend (list (- (car ur) 0.5373) (- (cadr ll) 0.3335))
                    (function (lambda (m) (and (< (cadr m) (cadr ll))
                                               (> (car m) (- (car ll) 1.0)) (< (car m) (+ (car ur) 1.3))))))
  (command "_.UNDO" "_E")
  (princ (strcat "\nSHELLUT: " (itoa n) " course(s), " (if nodim "heights not given (no dimensions)" (strcat (sut:fmt total) " overall")) ", readings "
                 (cond
                   ((= pat "Grid") (if (= grid "Each") "5-point grid in each course" "5-point grid in picked areas"))
                   ((= pat "Tmb")
                   (strcat rows " (top/middle/bottom) " (if (= tmb "Each") "of each course" "of the overall shell")))
                   (t (strcat "1\" then every " (sut:fmt sp) (if (= from "1") " from the 1\" point" " from the bottom weld"))))
                 "."))
  ))                                            ; end of the not-Pick branch
  (princ))

;;; 5-point grid in the rectangle lo-hi: corners 0.1 in (less on a very small
;;; area) plus the center
(setq *sut-grid-in* 0.1)
(defun sut:grid5 (lo hi) (sut:grid5x lo hi *sut-app*))
(defun sut:grid5x (lo hi app / i x1 x2 y1 y2)
  (setq i (min *sut-grid-in* (/ (- (car hi) (car lo)) 4.0) (/ (- (cadr hi) (cadr lo)) 4.0))
        x1 (+ (car lo) i) x2 (- (car hi) i) y1 (+ (cadr lo) i) y2 (- (cadr hi) i))
  (sut:dotx (list x1 y1) app) (sut:dotx (list x2 y1) app)
  (sut:dotx (list x1 y2) app) (sut:dotx (list x2 y2) app)
  (sut:dotx (list (/ (+ (car lo) (car hi)) 2.0) (/ (+ (cadr lo) (cadr hi)) 2.0)) app))

;;; picked-area grids (patch plates etc.): tagged SHELLUTGRID so a normal
;;; SHELLUT run never erases them, and adding them never erases anything
(defun sut:pick-grids ( / p1 p2 cnt)
  (regapp *sut-grid-app*)
  (setq cnt 0)
  (command "_.UNDO" "_BE")
  (while (setq p1 (getpoint "\nFirst corner of grid area (patch plate etc.) <Enter when done>: "))
    (if (setq p2 (getcorner p1 "\nOpposite corner: "))
      (progn
        (sut:grid5x (list (min (car p1) (car p2)) (min (cadr p1) (cadr p2)))
                    (list (max (car p1) (car p2)) (max (cadr p1) (cadr p2))) *sut-grid-app*)
        (setq cnt (1+ cnt)))))
  (if (> cnt 0) (sut:place-legend nil nil))     ; make sure the border has its UT legend
  (command "_.UNDO" "_E")
  (princ (strcat "\nSHELLUT: added " (itoa cnt) " 5-point grid(s); existing UT dots were kept."))
  (princ))

;;; SHELLGRID: go straight to picking grid areas (adds only, no other prompts)
(defun c:SHELLGRID () (sut:pick-grids))

;;; SHELLGRIDCLEAR: remove only the picked-area grids
(defun c:SHELLGRIDCLEAR ()
  (sut:clear-app *sut-grid-app*) (princ "\nPicked 5-point grids removed.") (princ))

;;; ---------------------------------------------------------------- Box runs
;;; SHELLUT > Box (or SHELLUTBOX): pick a box anywhere (a course above or
;;; below the others, part of a course ...) and run the reading options for
;;; that box only. Nothing outside the box is touched: no course breaks, no
;;; dimensions, no other readings. Box items are tagged SHELLUTBOX with their
;;; box corners, so:
;;;   - a normal SHELLUT run never erases them;
;;;   - a new box only replaces the readings of an earlier box it overlaps
;;;     (redo a box by picking it again); boxes on other courses stay, and
;;;     each box can have its own layout / spacing / angles.
(defun sut:box-items ( / ss i e out)
  ;; ((ename x1 y1 x2 y2) ...) for every Box item
  (if (setq ss (ssget "_X" (list (list -3 (list *sut-box-app*)))))
    (progn (setq i 0)
      (while (< i (sslength ss))
        (setq e (ssname ss i) i (1+ i))
        (setq out (cons (cons e (mapcar 'cdr (vl-remove-if-not '(lambda (p) (= (car p) 1040))
                                               (cdr (cadr (assoc -3 (entget e (list *sut-box-app*))))))))
                        out)))))
  out)

(defun sut:box-erase (x1 y1 x2 y2 / bx)
  ;; erase the readings of any earlier box that overlaps this one
  (foreach it (sut:box-items)
    (setq bx (cdr it))
    (if (and (= (length bx) 4)
             (< (car bx) (- x2 1e-4)) (> (caddr bx) (+ x1 1e-4))
             (< (cadr bx) (- y2 1e-4)) (> (cadddr bx) (+ y1 1e-4)))
      (entdel (car it)))))

(defun sut:breaks-in (x1 y1 x2 y2 / ss i e ed y out)
  ;; y of SHELLUT course-break lines that cross the box (dots stay off them)
  (if (setq ss (ssget "_X" (list '(0 . "LINE") (list -3 (list *sut-app*)))))
    (progn (setq i 0)
      (while (< i (sslength ss))
        (setq e (ssname ss i) i (1+ i) ed (entget e (list *sut-app*)) y (caddr (assoc 10 ed)))
        (if (and (= (cdr (assoc 1000 (cdr (cadr (assoc -3 ed))))) "BREAK")
                 (< (+ y1 1e-6) y (- y2 1e-6))
                 (< (min (cadr (assoc 10 ed)) (cadr (assoc 11 ed))) x2)
                 (> (max (cadr (assoc 10 ed)) (cadr (assoc 11 ed))) x1))
          (setq out (cons y out))))))
  out)

(defun sut:course-lines-in (x1 y1 x2 y2 / ss i e ed p q y xm out)
  ;; y of every horizontal course line (weld seam) that crosses the box:
  ;; SHELLUT course breaks plus plain LINEs already drawn on the sheet that
  ;; run through the middle of the box. Not counted: lines within *sut-clear*
  ;; of the box's top / bottom edge, and lines on the GRID LINES / GRAY layers.
  ;; Sorted bottom to top, duplicates removed.
  (setq xm (/ (+ x1 x2) 2.0) out (sut:breaks-in x1 y1 x2 y2))
  (if (setq ss (ssget "_X" '((0 . "LINE"))))
    (progn (setq i 0)
      (while (< i (sslength ss))
        (setq e (ssname ss i) i (1+ i) ed (entget e)
              p (cdr (assoc 10 ed)) q (cdr (assoc 11 ed)) y (cadr p))
        (if (and (equal (cadr p) (cadr q) 1e-6)
                 (not (wcmatch (strcase (cdr (assoc 8 ed))) "GRID LINES,GRAY"))
                 (< (+ y1 *sut-clear*) y (- y2 *sut-clear*))
                 (<= (min (car p) (car q)) xm (max (car p) (car q))))
          (setq out (cons y out))))))
  (setq out (vl-sort out '<) ed nil)
  (foreach y out
    (if (or (not ed) (> (- y (car ed)) 1e-4)) (setq ed (cons y ed))))
  (reverse ed))

(defun sut:box-run ( / p1 p2 x1 y1 x2 y2 bw bh h nodim total pat rows sp spstr from tmb
                       cls segs lo base hb aL aR span a0 da ang rel xs one d dists y0 seams outl lts)
  (setq p1 (getpoint "\nFirst corner of the UT box: "))
  (if (and p1 (setq p2 (getcorner p1 "\nOpposite corner: ")))
    (progn
      (setq x1 (min (car p1) (car p2)) x2 (max (car p1) (car p2))
            y1 (min (cadr p1) (cadr p2)) y2 (max (cadr p1) (cadr p2))
            bw (- x2 x1) bh (- y2 y1))
      ;; real height of the shell inside the box
      (setq h (sut:height (sut:getstr "\nShell height inside the box (e.g. 8', 9'-7 5/8\", 0 = not known)"
                                      (sut:fmt (sut:get "BOXH" 8.0)))))
      (if (not h) (progn (princ "\nCould not read the height.") (exit)))
      (sut:put "BOXH" h)
      (setq nodim (<= h 0.0) total (if nodim 1.0 h))
      ;; reading layout for this box
      (if nodim
        (progn
          (initget "Tmb Grid")
          (setq pat (getkword (strcat "\nUT reading layout in the box [Tmb (top-middle-bottom)/Grid (5-point)] <"
                                      (if (= (sut:get "BOXPAT" "Feet") "Grid") "Grid" "Tmb") ">: ")))
          (if (not pat) (setq pat (if (= (sut:get "BOXPAT" "Feet") "Grid") "Grid" "Tmb"))))
        (progn
          (initget "Feet Tmb Grid")
          (setq pat (getkword (strcat "\nUT reading layout in the box [Feet/Tmb (top-middle-bottom)/Grid (5-point)] <"
                                      (sut:get "BOXPAT" "Feet") ">: ")))
          (if (not pat) (setq pat (sut:get "BOXPAT" "Feet")))))
      (sut:put "BOXPAT" pat)
      ;; course lines (weld seams) crossing the box
      (setq cls (sut:course-lines-in x1 y1 x2 y2))
      (cond
        ((= pat "Tmb")
         ;; top / middle / bottom of each course in the box, or of the whole box
         (initget "Each Whole")
         (setq tmb (getkword (strcat "\nTop/middle/bottom for [Each course in the box (" (itoa (1+ (length cls)))
                                     " found)/Whole box] <" (sut:get "BOXTMB" "Each") ">: ")))
         (if (not tmb) (setq tmb (sut:get "BOXTMB" "Each")))
         (sut:put "BOXTMB" tmb)
         (setq rows "")
         (while (= rows "")
           (setq rows (strcase (sut:getstr "\nLocations to use: T=top M=middle B=bottom, any 1, 2 or all 3 (e.g. T, TB, TMB)"
                                           (sut:get "BOXROWS" "TMB"))))
           (if (not (wcmatch rows "*[TMB]*"))
             (progn (princ "\nEnter T, M and/or B.") (setq rows ""))))
         (sut:put "BOXROWS" rows))
        ((= pat "Feet")
         (setq spstr (sut:getstr "\nSpacing between readings (e.g. 6\", 1', 2', 1'-6\")" (sut:fmt (sut:get "BOXSP" 1.0))))
         (setq sp (sut:parse-ft spstr))
         (if (not sp) (progn (princ "\nCould not read the spacing.") (exit)))
         (sut:put "BOXSP" sp)
         (princ "\n  Bottom = 1\", 1', 2' ...    Oneinch = 1\", 1'-1\", 2'-1\" ...  (from the bottom of the box)")
         (initget "Bottom Oneinch")
         (setq from (getkword (strcat "\nMeasure spacing from [Bottom/Oneinch] <"
                                      (if (= (sut:get "BOXFROM" "B") "1") "Oneinch" "Bottom") ">: ")))
         (setq from (cond ((= from "Oneinch") "1") ((= from "Bottom") "B") (t (sut:get "BOXFROM" "B"))))
         (sut:put "BOXFROM" from)))
      ;; circumferential locations: the box edges are given in degrees
      (if (/= pat "Grid")
        (progn
          (setq aL (getreal (strcat "\nDegrees at the box's LEFT edge <" (rtos (sut:get "BOXAL" 0.0) 2 0) ">: ")))
          (if (not aL) (setq aL (sut:get "BOXAL" 0.0)))
          (setq aR (getreal (strcat "\nDegrees at the box's RIGHT edge <" (rtos (sut:get "BOXAR" 360.0) 2 0) ">: ")))
          (if (not aR) (setq aR (sut:get "BOXAR" 360.0)))
          (setq a0 (getreal (strcat "\nFirst reading location in degrees <" (rtos (sut:get "BOXA0" 0.0) 2 0) ">: ")))
          (if (not a0) (setq a0 (sut:get "BOXA0" 0.0)))
          (initget 6)
          (setq da (getreal (strcat "\nDegrees between reading locations <" (rtos (sut:get "BOXDA" 45.0) 2 0) ">: ")))
          (if (not da) (setq da (sut:get "BOXDA" 45.0)))
          (sut:put "BOXAL" aL) (sut:put "BOXAR" aR) (sut:put "BOXA0" a0) (sut:put "BOXDA" da)))
      (initget "Yes No")
      (setq outl (getkword "\nOutline the box (HIDDEN2 on UT & NOZZLES) [Yes/No] <No>: "))
      ;; ---- draw (box only)
      (command "_.UNDO" "_BE")
      (sut:box-erase x1 y1 x2 y2)
      (setq *sut-cur-app* *sut-box-app*
            *sut-boxxd* (list (cons 1040 x1) (cons 1040 y1) (cons 1040 x2) (cons 1040 y2)))
      (if (= outl "Yes")
        (progn
          (if (not (tblsearch "LTYPE" "HIDDEN2"))
            (progn
              (setq lts (vla-get-linetypes (vla-get-activedocument (vlax-get-acad-object))))
              (vl-catch-all-apply 'vla-load (list lts "HIDDEN2" "acad.lin"))))
          (entmakex (append (list '(0 . "LWPOLYLINE") '(100 . "AcDbEntity") (cons 8 *sut-dot-layer*)
                                  '(6 . "HIDDEN2") '(100 . "AcDbPolyline") '(90 . 4) '(70 . 1)
                                  (list 10 x1 y1) (list 10 x2 y1) (list 10 x2 y2) (list 10 x1 y2))
                            (sut:xd "OUTLINE")))))
      (if (= pat "Grid")
        (sut:grid5x (list x1 y1) (list x2 y2) *sut-box-app*)
        (progn
          ;; x of each reading location inside the box: (x rel-angle)
          (setq span (- aR aL))
          (if (<= span 1e-6) (setq span (+ span 360.0)))
          (setq xs nil ang a0)
          (while (< ang (- (+ a0 360.0) 1e-6))
            (setq rel (rem (- ang aL) 360.0))
            (if (< rel 0) (setq rel (+ rel 360.0)))
            (if (> rel (- 360.0 1e-6)) (setq rel 0.0))
            (if (<= rel (+ span 1e-6)) (setq xs (cons (list (+ x1 (* bw (/ rel span))) rel) xs)))
            (setq ang (+ ang da)))
          ;; dots stay off the box edges and every course line inside the box
          (setq seams (append (list y1 y2) cls))
          (setq one (if nodim (* 0.06 (/ total bh)) (/ 1.0 12.0)))
          (if (= pat "Tmb")
            (progn
              ;; pieces of the box between course lines (Each), or the whole box;
              ;; heights in feet from the bottom of the box, in proportion to the drawing
              (setq segs (if (= tmb "Each") (append (list y1) cls (list y2)) (list y1 y2))
                    dists nil lo (car segs))
              (foreach hi (cdr segs)
                (setq base (* total (/ (- lo y1) bh)) hb (* total (/ (- hi lo) bh)))
                (setq dists (append dists
                                    (if (vl-string-search "B" rows) (list (cons (+ base one) "BOTTOM")))
                                    (if (vl-string-search "M" rows) (list (cons (+ base (/ hb 2.0)) "MIDDLE")))
                                    (if (vl-string-search "T" rows) (list (cons (+ base hb (- one)) "TOP"))))
                      lo hi)))
            (progn
              (setq dists (list one)
                    d (if (= from "1") (+ one sp) sp))
              (while (< d (- total one 1e-6))
                (if (> d (+ one 1e-6)) (setq dists (cons d dists)))
                (setq d (+ d sp)))
              (setq dists (mapcar '(lambda (v) (cons v (sut:fmt v))) (reverse (cons (- total one) dists))))))
          (foreach dl dists
            (setq d (car dl) y0 (+ y1 (* bh (/ d total))))
            (foreach sy seams
              (if (< (abs (- y0 sy)) *sut-clear*)
                (setq y0 (if (or (equal sy y2 1e-6) (= (cdr dl) "TOP"))
                           (- sy *sut-clear*) (+ sy *sut-clear*)))))
            ;; full 360 box split at 0 deg: half dot on each edge
            (foreach xr xs
              (if (and (< (cadr xr) 1e-6) (> span (- 360.0 1e-6)))
                (progn (sut:half-dot (list x1 y0) "R") (sut:half-dot (list x2 y0) "L"))
                (sut:dot (list (car xr) y0))))
            (sut:label (+ x2 *sut-lbl-dx*) y0 (cdr dl)))))
      (setq *sut-cur-app* *sut-app* *sut-boxxd* nil)
      (sut:place-legend nil nil)                 ; make sure the border has its UT legend
      (command "_.UNDO" "_E")
      (princ (strcat "\nSHELLUT Box: readings drawn in the box only ("
                     (cond ((= pat "Grid") "5-point grid")
                           ((= pat "Tmb") (strcat rows " top/middle/bottom "
                                                  (if (= tmb "Each")
                                                    (strcat "of each course in the box, " (itoa (1+ (length cls))) " course(s)")
                                                    "of the whole box")))
                           (t (strcat "1\" then every " (sut:fmt sp))))
                     "); nothing outside the box was changed."))))
  (princ))

;;; SHELLUTBOX: go straight to a Box run
(defun c:SHELLUTBOX ()
  (regapp *sut-app*) (regapp *sut-box-app*)
  (setq *sut-cur-app* *sut-app* *sut-boxxd* nil)
  (sut:box-run))

;;; SHELLUTBOXCLEAR: remove one box's readings (pick inside it) or all of them
(defun c:SHELLUTBOXCLEAR ( / p n bx)
  (setq p (getpoint "\nPick inside the box to clear <Enter = clear ALL box readings>: ") n 0)
  (foreach it (sut:box-items)
    (setq bx (cdr it))
    (if (or (not p)
            (and (= (length bx) 4) (<= (car bx) (car p) (caddr bx)) (<= (cadr bx) (cadr p) (cadddr bx))))
      (progn (entdel (car it)) (setq n (1+ n)))))
  (princ (strcat "\n" (itoa n) " box item(s) removed."))
  (princ))

;;; SHELLUTCLEAR: remove everything SHELLUT drew, picked grids and boxes included
(defun c:SHELLUTCLEAR ()
  (sut:clear) (sut:clear-app *sut-grid-app*) (sut:clear-app *sut-box-app*)
  (princ "\nSHELLUT items removed.") (princ))

(princ "\nSHELLUT loaded: SHELLUT (option Box), SHELLUTBOX, SHELLUTBOXCLEAR, SHELLGRID, SHELLGRIDCLEAR, SHELLUTCLEAR.")
(princ)
