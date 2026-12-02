# GitHub 專案 02：GenericMappingTools/gshhg-gmt

- 日期：2026-11-26
- URL：https://github.com/GenericMappingTools/gshhg-gmt
- 描述：Scripts and raw data that combine to produce the GSHHG data sets for GMT
- Stars：37  |  Forks：4  |  Language：C
- License：LGPL-3.0
- Topics：
- 更新時間：2026-11-24T11:53:25+00:00
- 論文層級：Tier 4（一般期刊）（海事）
- 配對論文：https://doi.org/10.1038/s43247-026-04229-w
- 品質分數：7/10 [paper_paired]

## 在做什麼
Scripts and raw data that combine to produce the GSHHG data sets for GMT
# GSHHG: Global Self-consistent Hierarchical High-resolution Geography
This repository contains the data and scripts that maintain and build
the gmt-gshhg package used by GMT.
GMT uses the coast (https://docs.generic-mapping-tools.org/latest/coast.html)
utility to access a version of the GSHHG data specially formatted for GMT. The
GSHHG data have strengths and weaknesses. It is global and open source, but is
based on relatively old datasets and hence may not be accurate enough for very
large-scale mapping projects. The current GSHHG version used by GMT is 2.3.7.
Below is a mostly technical description of how the GSHHG data set was assembled,
processed, and formatted to meet the requirements

主要語言：C；Stars：37；License：LGPL-3.0

## 技術
Below is a mostly technical description of how the GSHHG data set was assembled,
features. To avoid cluttering the map with insignificant detail we only
plot features (i.e., polygons) that exceed 500 km 2 in area.
Smaller features would only occupy a few pixels on the plot and make the
reproduce the dominant geographic features in the region. We cut back on
minor features less than 100 km 2 in area. We still add
reproduce the dominant geographic features in the region. This time, we
ignore features less than 20 km 2 in area. Although the script
geographic features within the region. Because of the small scale we
only ignore features less than 1 km 2 in area. The high
features are ignored. The full resolution has undergone no decimation
## Technical Details
here is that we have duplicates of polygons: most of the features in
include and which ones to ignore. We used two techniques to address
same geographic feature, or (2) a misplaced WDB polygon (e.g., a
polygons since we would like the option to plot only features that
accessed rapidly. Likewise, if you want to plot a world map on a
feature is smaller than the cutoff specified by the user. The

## 架構
This data set consists of three related components:

## README 摘錄（節選）
```text
# GSHHG: Global Self-consistent Hierarchical High-resolution Geography
This repository contains the data and scripts that maintain and build
the gmt-gshhg package used by GMT.
GMT uses the coast (https://docs.generic-mapping-tools.org/latest/coast.html)
utility to access a version of the GSHHG data specially formatted for GMT. The
GSHHG data have strengths and weaknesses. It is global and open source, but is
based on relatively old datasets and hence may not be accurate enough for very
large-scale mapping projects. The current GSHHG version used by GMT is 2.3.7.
Below is a mostly technical description of how the GSHHG data set was assembled,
processed, and formatted to meet the requirements of GMT.
## Download
You can download the latest gshhg-gmt package from
GitHub releases (https://github.com/GenericMappingTools/gshhg-gmt)
or from the GMT main site (https://www.generic-mapping-tools.org/download/).
## The five resolutions
We will demonstrate the power of this database by starting with a
regional hemisphere map centered near Papua New Guinea and zoom in on a
specified point. The map regions will be specified in projected km from
the projection center, e.g., we may want the map to go from km to km in
the longitudinal and the latitudinal direction.
Also, as we zoom in on the projection center we want to draw the outline
of the next map region on the plot. To do that we use the **-SJ** option
in plot (https://docs.generic-mapping-tools.org/latest/plothtml).
### The crude resolution (**-Dc**)
We begin with an azimuthal equidistant map of the hemisphere centered on
130°21'E, 0°12'S, which is slightly west of New Guinea, near the Strait of
Dampier. The edges of the map are all 9000 km true distance from the
projection center. At this scale (and for global maps) the crude
resolution data will usually be adequate to capture the main geographic
features. To avoid cluttering the map with insignificant detail we only
plot features (i.e., polygons) that exceed 500 km 2 in area.
Smaller features would only occupy a few pixels on the plot and make the
map look "dirty". We also add national borders to the plot. The crude
database is heavily decimated and simplified by the DP-routine: The
total file size of the coastlines, rivers, and borders database is only
283 kbytes. The plot is produced by the script:
gmt begin GMT_App_K_1
gmt set GMT_THEME cookbook
gmt set MAP_GRID_CROSS_SIZE_PRIMARY 0 MAP_ANNOT_MIN_SPACING 0.3i \
MAP_ANNOT_OBLIQUE lon_parallel,lat_horizontal,tick_normal
gmt coast -R-9000/9000/-9000/9000+uk -JE130.35/-0.2/3.5i -Dc \
- A500 -Gburlywood -Sazure -Wthinnest -N1/thinnest,- -B20g20 -BWSne
echo 130.35 -0.2 | gmt plot -SJ-4000 -Wthicker
gmt end show
Here, we use the MAP_ANNOT_OBLIQUE (https://docs.generic-mapping-tools.org/latest/gmt.conf.html#term-MAP_ANNOT_OBLIQUE)
setting to achieve horizontal annotations and set
MAP_ANNOT_MIN_SPACING (https://docs.generic-mapping-tools.org/latest/gmt.conf.html#term-MAP_ANNOT_MIN_SPACING)
to suppress some longitudinal annotations near the S pole that otherwise would
overprint. The square box indicates the outline of the next map.
### The low resolution (**-Dl**)
We have now reduced the map area by zooming in on the map center. Now,
the edges of the map are all 2000 km true distance from the projection
center. At this scale we choose the low resolution data that faithfully
reproduce the dominant geographic features in the region. We cut back on
minor features less than 100 km 2 in area. We still add
national borders to the plot. The low database is less decimated and
simplified by the DP-routine: The total file size of the coastlines,
rivers, and borders combined grows to 907 kbytes; it is the default
resolution in GMT. The plot is generated by the script:
gmt begin GMT_App_K_2
gmt set GMT_THEME cookbook
gmt coast -R-2000/2000/-2000/2000+uk -JE130.35/-0.2/3.5i -Dl -A100 \
- Gburlywood -Sazure -Wthinnest -N1/thinnest,- -B10g5 -BWSne
echo 130.35 -0.2 | gmt plot -SJ-1000 -Wthicker
gmt end show
```
