# Nape band on Short and Teen from behind: fixed

Short and Teen characters no longer show a band of hair colour between the back of the head and the collar, on both bodies, from behind and 3/4 behind. Regular-height characters and children are pixel-identical to main. Picture: nape.png (before | after, 5x).

**Cause.** On the Short body the head drops 14 rows but the collar only 10, so the head sits 4 rows deeper between the shoulders. From behind, the tool removes the nape from the collar line down; at regular height the head never reaches that line. On Short it removed 2 to 4 rows. A second rule then treated that gap as missing hair and filled it, making the band. Switching that rule off removed the band.

**Fix.** The nape is now removed lower by however much deeper the head sits than at regular height, never below the collar. A Short head therefore shows exactly the nape rows a regular head shows, and the rest goes under the collar. At regular height and on children nothing changes. There is no special case, and the body pack is unchanged.

**Checked.** Full test set ALL PASSED (build md5 22a8dc8a). Identity set of 724 pictures: all regular-height pictures identical; the 64 that change are Short back views, rows 49-51. All 45 hairstyles plus hijab and bald on both bodies at three heights (828 pictures): regular and front views identical, no new holes, the band gone. Children: 736 pictures identical. Pack gate byte-identical.

**Still wrong.** From behind, hair grows into the outline of a full beard (Charles; random bearded looks), at every height. It is a separate fix for Chris to see first.
