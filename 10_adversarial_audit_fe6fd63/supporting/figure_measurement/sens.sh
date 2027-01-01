#!/bin/sh
# Sensitivity of the per-trade counts to the assumed bar geometry (offset shift in px, bar-width fraction).
for pre in img160 img195; do
 for d in -0.0625 0 0.0625; do for w in 0.79 0.80 0.81; do
  python3 -I decode.py $pre sens_tmp.tsv $d $w | head -1 | sed 's/worst.*//' | tr '\n' ' '
  if [ $pre = img160 ]; then lo=772.2; else lo=774.1; fi
  awk -F'\t' -v lo=$lo -v d=$d -v w=$w 'NR>1 && $10!=9 {if($5>=lo)a++; if($5>=lo-1.2 && $5<lo)b++; if($4>0)l++; if($3==1)wn++} END{printf "| shift=%s wfrac=%s floor_or_beyond=%d within1.2px_above=%d losers=%d winners=%d\n",d,w,a,b,l,wn}' sens_tmp.tsv
 done; done
done
rm -f sens_tmp.tsv
