; rmsynth.pro -- legacy IDL RM synthesis for one spectrum.
; Typical of code inherited from an older thesis: correct, but loop-based,
; IDL index order, and easy to mistranslate.

function rmsynth_1d, q, u, freq_hz, phi
  c    = 2.99792458d8                    ; 'd' suffix: double precision
  lam2 = (c / freq_hz)^2
  l0   = total(lam2) / n_elements(lam2)  ; unweighted mean lambda^2
  nphi = n_elements(phi)
  fdf  = dcomplexarr(nphi)
  p    = dcomplex(q, u)                  ; P = Q + iU
  for k = 0L, nphi - 1 do begin
    arg    = -2d * phi[k] * (lam2 - l0)
    fdf[k] = total(p * dcomplex(cos(arg), sin(arg))) / n_elements(lam2)
  endfor
  return, fdf
end

function pol_angle, q, u
  return, 0.5 * atan(u, q)               ; two-argument form: atan(y, x)
end

; Cube usage elsewhere in the old code:  spec = cube[x, y, *]
; IDL arrays are column-major: the FIRST index is x (RA), the last is the
; channel. numpy reads the same FITS file as cube[chan, y, x].
