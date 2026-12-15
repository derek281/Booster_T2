# Source atlas · Part 59

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_058.md) · [Next part](part_060.md)

<a id="f-bdb4c9501d2722"></a>

#### 10.629 Booster_T2/dashboard/frontend/src/styles/perception.css

- Package and format — · css · browser / Node.js build. 666 lines.
- Role perception — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```css
    1  /*
    2   * Perception page (2026-10-07):
    3   *   header: title · subtitle | Display Options (run switches) · View
    4   *   colour stream (detections, faces, skeletons)  | camera status · pipeline status
    5   *                                                 | detection · faces · poses
    6   *   depth stream (obstacles, zones)               | depth status · obstacles · obstacle table
    7   * On a desktop window the page fills the viewport; small windows scroll.
    8   */
    9  
   10  /* ---- One-screen frame ---- */
   11  .page.perception {
   12    height: 100%;
   13    min-height: 760px;
   14    gap: 10px;
   15  }
   16  
   17  /* ---- Header ---- */
   18  .perception__header {
   19    flex-wrap: nowrap;
   20    align-items: center;
   21    gap: var(--space-4);
   22  }
   23  .perception__header .page-header__heading {
   24    flex: 1;
   25    flex-wrap: nowrap;
   26    align-items: center;
   27    min-width: 0;
   28  }
   29  .perception__header .page-header__title-row {
   30    flex-shrink: 0;
   31  }
   32  .perception__header .page-header__title {
   33    font-size: 30px;
   34  }
   35  .perception__header .page-header__subtitle {
   36    min-width: 0;
   37    overflow: hidden;
   38    color: var(--text);
   39    font-size: var(--fs-md);
   40    white-space: nowrap;
   41    text-overflow: ellipsis;
   42  }
   43  .perception__tools {
   44    flex-shrink: 0;
   45    flex-wrap: nowrap;
   46    align-items: stretch;
   47    gap: var(--space-2);
   48  }
   49  .popts,
   50  .pview {
   51    display: flex;
   52    flex-wrap: wrap;
   53    align-items: center;
   54    gap: 4px 18px;
   55    margin: 0;
   56    padding: 7px 14px 9px;
   57    border: 1px solid var(--border);
   58    border-radius: var(--radius-md);
   59    background: var(--bg-panel);
   60  }
   61  .popts:disabled {
   62    opacity: var(--opacity-disabled);
   63  }
   64  .popts__title {
   65    flex-basis: 100%;
   66    float: left;
   67    padding: 0;
   68    color: var(--text-strong);
   69    font-size: var(--fs-sm);
   70    font-weight: var(--fw-bold);
   71  }
   72  .popts__item {
   73    position: relative;
   74    display: inline-flex;
   75    align-items: center;
   76    gap: 7px;
   77    color: var(--text);
   78    font-size: var(--fs-sm);
   79    white-space: nowrap;
   80    cursor: pointer;
   81  }
   82  .popts__item input {
   83    position: absolute;
   84    opacity: 0;
   85    pointer-events: none;
   86  }
   87  .popts__box {
   88    display: inline-grid;
   89    place-items: center;
   90    width: 18px;
   91    height: 18px;
   92    border: 2px solid var(--border-strong);
   93    border-radius: 4px;
   94    color: transparent;
   95    transition: background var(--dur-fast) var(--ease), border-color var(--dur-fast) var(--ease);
   96  }
   97  .popts__box path {
   98    fill: none;
   99    stroke: currentColor;
  100    stroke-width: 2.6;
  101    stroke-linecap: round;
  102    stroke-linejoin: round;
  103  }
  104  .popts__item input:checked + .popts__box {
  105    border-color: var(--accent);
  106    background: var(--accent);
  107    color: var(--on-accent);
  108  }
  109  .popts__item input:focus-visible + .popts__box {
  110    outline: var(--focus-ring-width) solid var(--focus-ring);
  111    outline-offset: 2px;
  112  }
  113  .popts__item--busy {
  114    cursor: progress;
  115  }
  116  .popts__item--busy .popts__box {
  117    animation: popts-busy 0.9s var(--ease) infinite alternate;
  118  }
  119  @keyframes popts-busy {
  120    to {
  121      opacity: 0.35;
  122    }
  123  }
  124  .pview {
  125    min-width: 190px;
  126  }
  127  .pview select {
  128    flex: 1;
  129    height: 28px;
  130    padding: 0 8px;
  131    border: 1px solid var(--border-strong);
  132    border-radius: var(--radius-sm);
  133    background: var(--bg-inset);
  134    color: var(--text);
  135    font: inherit;
  136    font-size: var(--fs-sm);
  137  }
  138  .perception__notice {
  139    padding: 6px 12px;
  140    border: 1px solid color-mix(in srgb, var(--tone-warn) 45%, transparent);
  141    border-radius: var(--radius-md);
  142    background: color-mix(in srgb, var(--tone-warn) 10%, transparent);
  143    color: var(--text);
  144    font-size: var(--fs-sm);
  145  }
  146  
  147  /* ---- Body grid ---- */
  148  .perception__body {
  149    display: grid;
  150    flex: 1;
  151    min-height: 0;
  152    grid-template-columns: minmax(0, 1.27fr) minmax(0, 1fr);
  153    grid-template-rows: minmax(0, 1.25fr) minmax(0, 1fr);
  154    grid-template-areas:
  155      "color side"
  156      "depth side";
  157    gap: 10px;
  158  }
  159  .perception__body--color {
  160    grid-template-areas:
  161      "color side"
  162      "color side";
  163  }
  164  .perception__body--depth {
  165    grid-template-areas:
  166      "depth side"
  167      "depth side";
  168  }
  169  .pstream--color {
  170    grid-area: color;
  171  }
  172  .pstream--depth {
  173    grid-area: depth;
  174  }
  175  .perception__side {
  176    display: grid;
  177    grid-area: side;
  178    min-height: 0;
  179    grid-template-rows: minmax(0, 0.9fr) minmax(0, 1.05fr) minmax(0, 1fr);
  180    gap: 10px;
  181  }
  182  .perception__row {
  183    display: grid;
  184    min-height: 0;
  185    gap: 10px;
  186  }
  187  .perception__row--2 {
  188    grid-template-columns: repeat(2, minmax(0, 1fr));
  189  }
  190  .perception__row--3 {
  191    grid-template-columns: repeat(3, minmax(0, 1fr));
  192  }
  193  
  194  /* ---- Stream panels ---- */
  195  .pstream,
  196  .pcard {
  197    display: flex;
  198    flex-direction: column;
  199    min-width: 0;
  200    min-height: 0;
  201    border: 1px solid var(--border);
  202    border-radius: var(--radius-md);
  203    background: var(--bg-panel);
  204    box-shadow: var(--shadow-panel);
  205  }
  206  .pstream {
  207    padding: 10px 12px 12px;
  208  }
  209  .pstream__head {
  210    display: flex;
  211    align-items: center;
  212    gap: var(--space-3);
  213  }
  214  .pstream__title {
  215    flex: 1;
  216    min-width: 0;
  217    margin: 0;
  218    overflow: hidden;
  219    color: var(--text-strong);
  220    font-size: var(--fs-lg);
  221    font-weight: var(--fw-bold);
  222    white-space: nowrap;
  223    text-overflow: ellipsis;
  224  }
  225  .pstream__chips {
  226    display: inline-flex;
  227    flex-shrink: 0;
  228    border: 1px solid var(--border);
  229    border-radius: var(--radius-sm);
  230    background: var(--bg-inset);
  231    font-size: var(--fs-xs);
  232    font-variant-numeric: tabular-nums;
  233  }
  234  .pstream__chips span {
  235    padding: 3px 10px;
  236  }
  237  .pstream__chips span + span {
  238    border-left: 1px solid var(--border-strong);
  239  }
  240  .pstream__sub {
  241    display: flex;
  242    align-items: center;
  243    gap: var(--space-2);
  244    margin: 6px 0 8px;
  245    color: var(--text);
  246    font-size: var(--fs-sm);
  247  }
  248  .pstream__view {
  249    position: relative;
  250    display: grid;
  251    flex: 1;
  252    min-height: 0;
  253    place-items: center;
  254    overflow: hidden;
  255    border-radius: var(--radius-sm);
  256    background: var(--bg-inset);
  257  }
  258  .pstream__view--depth {
  259    grid-template-columns: minmax(0, 1fr) auto;
  260    gap: 8px;
  261    padding-right: 8px;
  262  }
  263  
  264  /* ---- Overlays (one SVG: image + results) ---- */
  265  .pviz {
  266    display: block;
  267    width: 100%;
  268    height: 100%;
  269  }
  270  .pviz__box {
  271    fill: none;
  272    stroke-width: 2.5;
  273  }
  274  .pviz__box--dashed {
  275    stroke-dasharray: 6 4;
  276  }
  277  .pviz__tag text {
  278    fill: var(--viz-label-text);
  279    font-family: var(--font-ui);
  280    font-weight: var(--fw-bold);
  281  }
  282  .pviz__limb {
  283    stroke-width: 3;
  284    stroke-linecap: round;
  285  }
  286  .pviz__joint {
  287    stroke: none;
  288  }
  289  .pviz__zone {
  290    stroke: none;
  291  }
  292  .pviz__zone--warning {
  293    fill: var(--viz-zone-caution);
  294  }
  295  .pviz__zone--caution {
  296    fill: var(--viz-zone-slow);
  297  }
  298  .pviz__zone--safe {
  299    fill: transparent;
  300  }
  301  .pviz__waiting {
  302    max-width: 46ch;
  303    margin: 0;
  304    padding: var(--space-4);
  305    color: var(--text-muted);
  306    font-size: var(--fs-sm);
  307    text-align: center;
  308  }
  309  
  310  /* ---- Depth legend ---- */
  311  .pdepth__legend {
  312    display: flex;
  313    flex-direction: column;
  314    align-self: stretch;
  315    justify-content: space-between;
  316    gap: 10px;
  317    padding: 8px 0;
  318  }
  319  .pdepth__layers {
  320    display: grid;
  321    gap: 6px;
  322    margin: 0;
  323    padding: 8px 12px;
  324    border: 1px solid var(--border-strong);
  325    border-radius: var(--radius-sm);
  326    background: var(--scrim);
  327    list-style: none;
  328  }
  329  .pradio {
  330    position: relative;
  331    display: flex;
  332    align-items: center;
  333    gap: 8px;
  334    color: var(--on-scrim);
  335    font-size: var(--fs-xs);
  336    white-space: nowrap;
  337    cursor: pointer;
  338  }
  339  .pradio input {
  340    position: absolute;
  341    opacity: 0;
  342  }
  343  .pradio__dot {
  344    width: 12px;
  345    height: 12px;
  346    border: 2px solid var(--text-muted);
  347    border-radius: 50%;
  348  }
  349  .pradio input:checked + .pradio__dot {
  350    border-color: var(--accent);
  351    background: radial-gradient(circle, var(--accent) 45%, transparent 50%);
  352  }
  353  .pradio input:focus-visible + .pradio__dot {
  354    outline: var(--focus-ring-width) solid var(--focus-ring);
  355  }
  356  .pradio--na {
  357    color: var(--text-faint);
  358    cursor: not-allowed;
  359  }
  360  .pdepth__scale {
  361    display: grid;
  362    flex: 1;
  363    min-height: 90px;
  364    grid-template-rows: auto 1fr;
  365    gap: 6px;
  366    color: var(--text);
  367    font-size: var(--fs-xs);
  368  }
  369  .pdepth__scale-body {
  370    display: flex;
  371    min-height: 0;
  372    gap: 6px;
  373  }
  374  .pdepth__scale-bar {
  375    width: 14px;
  376    border-radius: 2px;
  377    background: linear-gradient(180deg, var(--viz-2), var(--viz-6), var(--viz-5), var(--viz-4), var(--viz-3));
  378  }
  379  .pdepth__scale ol {
  380    position: relative;
  381    flex: 1;
  382    margin: 0;
  383    padding: 0;
  384    list-style: none;
  385    font-variant-numeric: tabular-nums;
  386  }
  387  .pdepth__scale li {
  388    position: absolute;
  389    top: var(--at);
  390    transform: translateY(-50%);
  391  }
  392  .pdepth__zones {
  393    position: absolute;
  394    bottom: 8px;
  395    left: 12px;
  396    display: flex;
  397    gap: var(--space-3);
  398  }
  399  .pdepth__zone {
  400    padding: 2px 10px;
  401    border-radius: var(--radius-sm);
  402    background: var(--scrim);
  403    font-size: var(--fs-xs);
  404    font-weight: var(--fw-bold);
  405  }
  406  .pdepth__zone--caution {
  407    color: var(--tone-error);
  408  }
  409  .pdepth__zone--slow {
  410    color: var(--tone-warn);
  411  }
  412  
  413  /* ---- Cards ---- */
  414  .pcard {
  415    padding: 10px 14px;
  416    overflow: hidden;
  417  }
  418  .pcard__head {
  419    display: flex;
  420    align-items: center;
  421    gap: 10px;
  422    color: var(--text-strong);
  423  }
  424  .pcard__head > svg {
  425    flex-shrink: 0;
  426    color: var(--text-strong);
  427  }
  428  .pcard__title {
  429    min-width: 0;
  430    margin: 0;
  431    overflow: hidden;
  432    white-space: nowrap;
  433    text-overflow: ellipsis;
  434    font-size: var(--fs-md);
  435    font-weight: var(--fw-bold);
  436  }
  437  .pcard__body {
  438    display: flex;
  439    flex: 1;
  440    flex-direction: column;
  441    min-height: 0;
  442    margin-top: 8px;
  443    overflow: auto;
  444  }
  445  .pcard__note {
  446    margin: 0;
  447    color: var(--text-muted);
  448    font-size: var(--fs-sm);
  449  }
  450  .pcard__note.tone-error {
  451    color: var(--tone);
  452  }
  453  .pcard__hint {
  454    margin: 4px 0 0;
  455    overflow: hidden;
  456    color: var(--text-muted);
  457    font-size: var(--fs-2xs);
  458    white-space: nowrap;
  459    text-overflow: ellipsis;
  460  }
  461  .pcard__hint a {
  462    color: var(--accent-strong);
  463  }
  464  .pcard__headline {
  465    margin: -4px 0 6px 30px;
  466    color: var(--text);
  467    font-size: var(--fs-sm);
  468  }
  469  .pcard__headline b {
  470    margin-right: 4px;
  471    color: var(--accent-strong);
  472    font-size: 24px;
  473  }
  474  
  475  .ppill {
  476    display: inline-flex;
  477    align-items: center;
  478    gap: 6px;
  479    padding: 2px 10px;
  480    border: 1px solid color-mix(in srgb, var(--tone) 70%, transparent);
  481    border-radius: var(--radius-sm);
  482    background: color-mix(in srgb, var(--tone) 16%, transparent);
  483    color: var(--tone);
  484    font-size: var(--fs-xs);
  485    font-weight: var(--fw-bold);
  486    letter-spacing: 0.04em;
  487  }
  488  .ppill__dot {
  489    width: 9px;
  490    height: 9px;
  491    border-radius: 50%;
  492    background: var(--tone);
  493    box-shadow: 0 0 6px var(--tone);
  494  }
  495  .pcard__head .ppill {
  496    flex-shrink: 0;
  497    margin-left: auto;
  498  }
  499  
  500  .prows {
  501    display: grid;
  502    gap: 5px;
  503    margin: 0;
  504    font-size: var(--fs-sm);
  505  }
  506  .prows__row {
  507    display: grid;
  508    grid-template-columns: minmax(0, 1fr) auto auto;
  509    align-items: center;
  510    gap: var(--space-3);
  511  }
  512  .prows dt {
  513    overflow: hidden;
  514    color: var(--text);
  515    white-space: nowrap;
  516    text-overflow: ellipsis;
  517  }
  518  .prows dd {
  519    margin: 0;
  520    color: var(--text-strong);
  521    font-variant-numeric: tabular-nums;
  522    text-align: right;
  523    white-space: nowrap;
  524  }
  525  .prows__extra {
  526    min-width: 52px;
  527  }
  528  
  529  .plist {
  530    --dot: var(--tone-neutral);
  531    display: grid;
  532    gap: 4px;
  533    margin: 0;
  534    padding: 6px 0 0;
  535    border-top: 1px solid var(--border);
  536    list-style: none;
  537    font-size: var(--fs-sm);
  538  }
  539  .plist li {
  540    display: grid;
  541    grid-template-columns: auto minmax(0, 1fr) auto;
  542    align-items: center;
  543    gap: 8px;
  544  }
  545  .plist__dot {
  546    width: 10px;
  547    height: 10px;
  548    border-radius: 50%;
  549    background: var(--dot);
  550  }
  551  .plist__name {
  552    overflow: hidden;
  553    white-space: nowrap;
  554    text-overflow: ellipsis;
  555  }
  556  .plist__value {
  557    color: var(--text-strong);
  558    font-variant-numeric: tabular-nums;
  559  }
  560  .plist__others {
  561    color: var(--text-muted);
  562  }
  563  .pface {
  564    width: 34px;
  565    height: 34px;
  566    border-radius: var(--radius-sm);
  567    background: var(--face) center / cover;
  568  }
  569  
  570  .pconf {
  571    display: grid;
  572    grid-template-columns: 1fr auto;
  573    gap: 4px;
  574    margin-top: auto;
  575    padding-top: 8px;
  576    font-size: var(--fs-xs);
  577  }
  578  .pconf__value {
  579    color: var(--text-strong);
  580    font-weight: var(--fw-bold);
  581  }
  582  .pconf__bar {
  583    grid-column: 1 / -1;
  584    height: 6px;
  585    border-radius: var(--radius-pill);
  586    background: linear-gradient(90deg, var(--accent) 0 var(--pct), var(--bg-inset) var(--pct));
  587  }
  588  
  589  .pzone {
  590    font-variant-numeric: tabular-nums;
  591  }
  592  .pzone--warning {
  593    color: var(--tone-error);
  594  }
  595  .pzone--caution {
  596    color: var(--tone-warn);
  597  }
  598  .pzone--safe {
  599    color: var(--tone-ok);
  600  }
  601  .pzone--big {
  602    font-size: var(--fs-lg);
  603  }
  604  
  605  .ptable {
  606    width: 100%;
  607    border-collapse: collapse;
  608    font-size: var(--fs-xs);
  609    font-variant-numeric: tabular-nums;
  610  }
  611  .ptable th {
  612    padding: 4px;
  613    border-bottom: 1px solid var(--border-strong);
  614    color: var(--text-muted);
  615    font-weight: var(--fw-medium);
  616    text-align: left;
  617  }
  618  .ptable td {
  619    padding: 5px 4px;
  620    border-bottom: 1px solid var(--border);
  621  }
  622  .ptable__zone {
  623    color: var(--zone);
  624    font-weight: var(--fw-bold);
  625  }
  626  
  627  /* ---- Small windows: stack and scroll ---- */
  628  @media (max-width: 1400px), (max-height: 760px) {
  629    .page.perception {
  630      height: auto;
  631      min-height: 0;
  632    }
  633    .perception__header {
  634      flex-wrap: wrap;
  635    }
  636    .perception__header .page-header__subtitle {
  637      white-space: normal;
  638    }
  639    .perception__tools {
  640      flex-wrap: wrap;
  641    }
  642    .perception__body,
  643    .perception__body--color,
  644    .perception__body--depth {
  645      grid-template-columns: minmax(0, 1fr);
  646      grid-template-rows: none;
  647      grid-template-areas: none;
  648    }
  649    .pstream--color,
  650    .pstream--depth,
  651    .perception__side {
  652      grid-area: auto;
  653    }
  654    .pstream__view {
  655      min-height: 320px;
  656    }
  657    .perception__side {
  658      grid-template-rows: none;
  659    }
  660  }
  661  @media (max-width: 900px) {
  662    .perception__row--2,
  663    .perception__row--3 {
  664      grid-template-columns: minmax(0, 1fr);
  665    }
  666  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Perception page (2026-10-07): | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | *   header: title · subtitle \| Display Options (run switches) · View | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | *   colour stream (detections, faces, skeletons)  \| camera status · pipeline status | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | *                                                 \| detection · faces · poses | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | *   depth stream (obstacles, zones)               \| depth status · obstacles · obstacle table | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | * On a desktop window the page fills the viewport; small windows scroll. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | /* ---- One-screen frame ---- */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | .page.perception { | Statement / continuation | Contributes .page.perception { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | height: 100%; | Statement / continuation | Contributes height: 100%; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | min-height: 760px; | Statement / continuation | Contributes min-height: 760px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | gap: 10px; | Statement / continuation | Contributes gap: 10px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | /* ---- Header ---- */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 | .perception__header { | Statement / continuation | Contributes .perception__header { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | flex-wrap: nowrap; | Statement / continuation | Contributes flex-wrap: nowrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | gap: var(--space-4); | Statement / continuation | Contributes gap: var(--space-4); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | .perception__header .page-header__heading { | Statement / continuation | Contributes .perception__header .page-header__heading { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | flex: 1; | Statement / continuation | Contributes flex: 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | flex-wrap: nowrap; | Statement / continuation | Contributes flex-wrap: nowrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | min-width: 0; | Statement / continuation | Contributes min-width: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | .perception__header .page-header__title-row { | Statement / continuation | Contributes .perception__header .page-header__title-row { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | flex-shrink: 0; | Statement / continuation | Contributes flex-shrink: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | .perception__header .page-header__title { | Statement / continuation | Contributes .perception__header .page-header__title { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | font-size: 30px; | Statement / continuation | Contributes font-size: 30px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | .perception__header .page-header__subtitle { | Statement / continuation | Contributes .perception__header .page-header__subtitle { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | min-width: 0; | Statement / continuation | Contributes min-width: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | overflow: hidden; | Statement / continuation | Contributes overflow: hidden; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | color: var(--text); | Statement / continuation | Contributes color: var(--text); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | font-size: var(--fs-md); | Statement / continuation | Contributes font-size: var(--fs-md); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | white-space: nowrap; | Statement / continuation | Contributes white-space: nowrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | text-overflow: ellipsis; | Statement / continuation | Contributes text-overflow: ellipsis; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | .perception__tools { | Statement / continuation | Contributes .perception__tools { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | flex-shrink: 0; | Statement / continuation | Contributes flex-shrink: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | flex-wrap: nowrap; | Statement / continuation | Contributes flex-wrap: nowrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | align-items: stretch; | Statement / continuation | Contributes align-items: stretch; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | gap: var(--space-2); | Statement / continuation | Contributes gap: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | .popts, | Statement / continuation | Contributes .popts, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | .pview { | Statement / continuation | Contributes .pview { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | flex-wrap: wrap; | Statement / continuation | Contributes flex-wrap: wrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | gap: 4px 18px; | Statement / continuation | Contributes gap: 4px 18px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | padding: 7px 14px 9px; | Statement / continuation | Contributes padding: 7px 14px 9px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | border: 1px solid var(--border); | Statement / continuation | Contributes border: 1px solid var(--border); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | border-radius: var(--radius-md); | Statement / continuation | Contributes border-radius: var(--radius-md); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | background: var(--bg-panel); | Statement / continuation | Contributes background: var(--bg-panel); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 | .popts:disabled { | Statement / continuation | Contributes .popts:disabled { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | opacity: var(--opacity-disabled); | Statement / continuation | Contributes opacity: var(--opacity-disabled); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | .popts__title { | Statement / continuation | Contributes .popts__title { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | flex-basis: 100%; | Statement / continuation | Contributes flex-basis: 100%; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | float: left; | Statement / continuation | Contributes float: left; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | padding: 0; | Statement / continuation | Contributes padding: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | font-weight: var(--fw-bold); | Statement / continuation | Contributes font-weight: var(--fw-bold); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 | .popts__item { | Statement / continuation | Contributes .popts__item { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | position: relative; | Statement / continuation | Contributes position: relative; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | display: inline-flex; | Statement / continuation | Contributes display: inline-flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | gap: 7px; | Statement / continuation | Contributes gap: 7px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | color: var(--text); | Statement / continuation | Contributes color: var(--text); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | white-space: nowrap; | Statement / continuation | Contributes white-space: nowrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | cursor: pointer; | Statement / continuation | Contributes cursor: pointer; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 | .popts__item input { | Statement / continuation | Contributes .popts__item input { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | position: absolute; | Statement / continuation | Contributes position: absolute; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | opacity: 0; | Statement / continuation | Contributes opacity: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | pointer-events: none; | Statement / continuation | Contributes pointer-events: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 | .popts__box { | Statement / continuation | Contributes .popts__box { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | display: inline-grid; | Statement / continuation | Contributes display: inline-grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | place-items: center; | Statement / continuation | Contributes place-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | width: 18px; | Statement / continuation | Contributes width: 18px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | height: 18px; | Statement / continuation | Contributes height: 18px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | border: 2px solid var(--border-strong); | Statement / continuation | Contributes border: 2px solid var(--border-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | border-radius: 4px; | Statement / continuation | Contributes border-radius: 4px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | color: transparent; | Statement / continuation | Contributes color: transparent; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | transition: background var(--dur-fast) var(--ease), border-color var(--dur-fast) var(--ease); | Statement / continuation | Contributes transition: background var(--dur-fast) var(--ease), border-color var(--dur-fast) var(--ease); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 | .popts__box path { | Statement / continuation | Contributes .popts__box path { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | fill: none; | Statement / continuation | Contributes fill: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | stroke: currentColor; | Statement / continuation | Contributes stroke: currentColor; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | stroke-width: 2.6; | Statement / continuation | Contributes stroke-width: 2.6; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | stroke-linecap: round; | Statement / continuation | Contributes stroke-linecap: round; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | stroke-linejoin: round; | Statement / continuation | Contributes stroke-linejoin: round; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 | .popts__item input:checked + .popts__box { | Statement / continuation | Contributes .popts__item input:checked + .popts__box { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | border-color: var(--accent); | Statement / continuation | Contributes border-color: var(--accent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | background: var(--accent); | Statement / continuation | Contributes background: var(--accent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | color: var(--on-accent); | Statement / continuation | Contributes color: var(--on-accent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 109 | .popts__item input:focus-visible + .popts__box { | Statement / continuation | Contributes .popts__item input:focus-visible + .popts__box { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | outline: var(--focus-ring-width) solid var(--focus-ring); | Statement / continuation | Contributes outline: var(--focus-ring-width) solid var(--focus-ring); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | outline-offset: 2px; | Statement / continuation | Contributes outline-offset: 2px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 | .popts__item--busy { | Statement / continuation | Contributes .popts__item--busy { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | cursor: progress; | Statement / continuation | Contributes cursor: progress; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 116 | .popts__item--busy .popts__box { | Statement / continuation | Contributes .popts__item--busy .popts__box { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | animation: popts-busy 0.9s var(--ease) infinite alternate; | Statement / continuation | Contributes animation: popts-busy 0.9s var(--ease) infinite alternate; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 | @keyframes popts-busy { | Statement / continuation | Contributes @keyframes popts-busy { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | to { | Statement / continuation | Contributes to { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | opacity: 0.35; | Statement / continuation | Contributes opacity: 0.35; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 123 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 | .pview { | Statement / continuation | Contributes .pview { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | min-width: 190px; | Statement / continuation | Contributes min-width: 190px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 127 | .pview select { | Statement / continuation | Contributes .pview select { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | flex: 1; | Statement / continuation | Contributes flex: 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | height: 28px; | Statement / continuation | Contributes height: 28px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | padding: 0 8px; | Statement / continuation | Contributes padding: 0 8px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | border: 1px solid var(--border-strong); | Statement / continuation | Contributes border: 1px solid var(--border-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | border-radius: var(--radius-sm); | Statement / continuation | Contributes border-radius: var(--radius-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | background: var(--bg-inset); | Statement / continuation | Contributes background: var(--bg-inset); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | color: var(--text); | Statement / continuation | Contributes color: var(--text); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | font: inherit; | Statement / continuation | Contributes font: inherit; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 138 | .perception__notice { | Statement / continuation | Contributes .perception__notice { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | padding: 6px 12px; | Statement / continuation | Contributes padding: 6px 12px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 | border: 1px solid color-mix(in srgb, var(--tone-warn) 45%, transparent); | Statement / continuation | Contributes border: 1px solid color-mix(in srgb, var(--tone-warn) 45%, transparent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | border-radius: var(--radius-md); | Statement / continuation | Contributes border-radius: var(--radius-md); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | background: color-mix(in srgb, var(--tone-warn) 10%, transparent); | Statement / continuation | Contributes background: color-mix(in srgb, var(--tone-warn) 10%, transparent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | color: var(--text); | Statement / continuation | Contributes color: var(--text); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | /* ---- Body grid ---- */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 148 | .perception__body { | Statement / continuation | Contributes .perception__body { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | flex: 1; | Statement / continuation | Contributes flex: 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 | min-height: 0; | Statement / continuation | Contributes min-height: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 152 | grid-template-columns: minmax(0, 1.27fr) minmax(0, 1fr); | Statement / continuation | Contributes grid-template-columns: minmax(0, 1.27fr) minmax(0, 1fr); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | grid-template-rows: minmax(0, 1.25fr) minmax(0, 1fr); | Statement / continuation | Contributes grid-template-rows: minmax(0, 1.25fr) minmax(0, 1fr); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 | grid-template-areas: | Statement / continuation | Contributes grid-template-areas: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | "color side" | Statement / continuation | Contributes "color side" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | "depth side"; | Statement / continuation | Contributes "depth side"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 | gap: 10px; | Statement / continuation | Contributes gap: 10px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 158 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 159 | .perception__body--color { | Statement / continuation | Contributes .perception__body--color { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | grid-template-areas: | Statement / continuation | Contributes grid-template-areas: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 161 | "color side" | Statement / continuation | Contributes "color side" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 | "color side"; | Statement / continuation | Contributes "color side"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 164 | .perception__body--depth { | Statement / continuation | Contributes .perception__body--depth { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | grid-template-areas: | Statement / continuation | Contributes grid-template-areas: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 | "depth side" | Statement / continuation | Contributes "depth side" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | "depth side"; | Statement / continuation | Contributes "depth side"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 169 | .pstream--color { | Statement / continuation | Contributes .pstream--color { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | grid-area: color; | Statement / continuation | Contributes grid-area: color; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 172 | .pstream--depth { | Statement / continuation | Contributes .pstream--depth { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 173 | grid-area: depth; | Statement / continuation | Contributes grid-area: depth; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 174 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 175 | .perception__side { | Statement / continuation | Contributes .perception__side { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | grid-area: side; | Statement / continuation | Contributes grid-area: side; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 | min-height: 0; | Statement / continuation | Contributes min-height: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 | grid-template-rows: minmax(0, 0.9fr) minmax(0, 1.05fr) minmax(0, 1fr); | Statement / continuation | Contributes grid-template-rows: minmax(0, 0.9fr) minmax(0, 1.05fr) minmax(0, 1fr); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | gap: 10px; | Statement / continuation | Contributes gap: 10px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 182 | .perception__row { | Statement / continuation | Contributes .perception__row { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 | min-height: 0; | Statement / continuation | Contributes min-height: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | gap: 10px; | Statement / continuation | Contributes gap: 10px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 187 | .perception__row--2 { | Statement / continuation | Contributes .perception__row--2 { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 188 | grid-template-columns: repeat(2, minmax(0, 1fr)); | Statement / continuation | Contributes grid-template-columns: repeat(2, minmax(0, 1fr)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 190 | .perception__row--3 { | Statement / continuation | Contributes .perception__row--3 { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 | grid-template-columns: repeat(3, minmax(0, 1fr)); | Statement / continuation | Contributes grid-template-columns: repeat(3, minmax(0, 1fr)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 192 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | /* ---- Stream panels ---- */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 195 | .pstream, | Statement / continuation | Contributes .pstream, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 196 | .pcard { | Statement / continuation | Contributes .pcard { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 | flex-direction: column; | Statement / continuation | Contributes flex-direction: column; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 | min-width: 0; | Statement / continuation | Contributes min-width: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 200 | min-height: 0; | Statement / continuation | Contributes min-height: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 201 | border: 1px solid var(--border); | Statement / continuation | Contributes border: 1px solid var(--border); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 202 | border-radius: var(--radius-md); | Statement / continuation | Contributes border-radius: var(--radius-md); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 203 | background: var(--bg-panel); | Statement / continuation | Contributes background: var(--bg-panel); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 204 | box-shadow: var(--shadow-panel); | Statement / continuation | Contributes box-shadow: var(--shadow-panel); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 206 | .pstream { | Statement / continuation | Contributes .pstream { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 | padding: 10px 12px 12px; | Statement / continuation | Contributes padding: 10px 12px 12px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 208 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 209 | .pstream__head { | Statement / continuation | Contributes .pstream__head { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 210 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 211 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 | gap: var(--space-3); | Statement / continuation | Contributes gap: var(--space-3); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 214 | .pstream__title { | Statement / continuation | Contributes .pstream__title { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 | flex: 1; | Statement / continuation | Contributes flex: 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 | min-width: 0; | Statement / continuation | Contributes min-width: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 217 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | overflow: hidden; | Statement / continuation | Contributes overflow: hidden; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 219 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 220 | font-size: var(--fs-lg); | Statement / continuation | Contributes font-size: var(--fs-lg); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 221 | font-weight: var(--fw-bold); | Statement / continuation | Contributes font-weight: var(--fw-bold); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | white-space: nowrap; | Statement / continuation | Contributes white-space: nowrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 223 | text-overflow: ellipsis; | Statement / continuation | Contributes text-overflow: ellipsis; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 224 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 225 | .pstream__chips { | Statement / continuation | Contributes .pstream__chips { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 226 | display: inline-flex; | Statement / continuation | Contributes display: inline-flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 227 | flex-shrink: 0; | Statement / continuation | Contributes flex-shrink: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | border: 1px solid var(--border); | Statement / continuation | Contributes border: 1px solid var(--border); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 229 | border-radius: var(--radius-sm); | Statement / continuation | Contributes border-radius: var(--radius-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 230 | background: var(--bg-inset); | Statement / continuation | Contributes background: var(--bg-inset); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 231 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 232 | font-variant-numeric: tabular-nums; | Statement / continuation | Contributes font-variant-numeric: tabular-nums; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 233 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 234 | .pstream__chips span { | Statement / continuation | Contributes .pstream__chips span { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 235 | padding: 3px 10px; | Statement / continuation | Contributes padding: 3px 10px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 236 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 237 | .pstream__chips span + span { | Statement / continuation | Contributes .pstream__chips span + span { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 238 | border-left: 1px solid var(--border-strong); | Statement / continuation | Contributes border-left: 1px solid var(--border-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 239 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 240 | .pstream__sub { | Statement / continuation | Contributes .pstream__sub { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 241 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 242 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 243 | gap: var(--space-2); | Statement / continuation | Contributes gap: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 244 | margin: 6px 0 8px; | Statement / continuation | Contributes margin: 6px 0 8px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 245 | color: var(--text); | Statement / continuation | Contributes color: var(--text); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 246 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 247 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 248 | .pstream__view { | Statement / continuation | Contributes .pstream__view { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 249 | position: relative; | Statement / continuation | Contributes position: relative; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 250 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 251 | flex: 1; | Statement / continuation | Contributes flex: 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 252 | min-height: 0; | Statement / continuation | Contributes min-height: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 253 | place-items: center; | Statement / continuation | Contributes place-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 254 | overflow: hidden; | Statement / continuation | Contributes overflow: hidden; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 255 | border-radius: var(--radius-sm); | Statement / continuation | Contributes border-radius: var(--radius-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 256 | background: var(--bg-inset); | Statement / continuation | Contributes background: var(--bg-inset); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 257 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 258 | .pstream__view--depth { | Statement / continuation | Contributes .pstream__view--depth { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 259 | grid-template-columns: minmax(0, 1fr) auto; | Statement / continuation | Contributes grid-template-columns: minmax(0, 1fr) auto; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 260 | gap: 8px; | Statement / continuation | Contributes gap: 8px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 261 | padding-right: 8px; | Statement / continuation | Contributes padding-right: 8px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 262 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 263 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 264 | /* ---- Overlays (one SVG: image + results) ---- */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 265 | .pviz { | Statement / continuation | Contributes .pviz { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 266 | display: block; | Statement / continuation | Contributes display: block; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 267 | width: 100%; | Statement / continuation | Contributes width: 100%; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 268 | height: 100%; | Statement / continuation | Contributes height: 100%; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 269 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 270 | .pviz__box { | Statement / continuation | Contributes .pviz__box { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 271 | fill: none; | Statement / continuation | Contributes fill: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 272 | stroke-width: 2.5; | Statement / continuation | Contributes stroke-width: 2.5; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 273 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 274 | .pviz__box--dashed { | Statement / continuation | Contributes .pviz__box--dashed { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 275 | stroke-dasharray: 6 4; | Statement / continuation | Contributes stroke-dasharray: 6 4; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 276 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 277 | .pviz__tag text { | Statement / continuation | Contributes .pviz__tag text { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 278 | fill: var(--viz-label-text); | Statement / continuation | Contributes fill: var(--viz-label-text); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 279 | font-family: var(--font-ui); | Statement / continuation | Contributes font-family: var(--font-ui); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 280 | font-weight: var(--fw-bold); | Statement / continuation | Contributes font-weight: var(--fw-bold); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 281 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 282 | .pviz__limb { | Statement / continuation | Contributes .pviz__limb { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 283 | stroke-width: 3; | Statement / continuation | Contributes stroke-width: 3; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 284 | stroke-linecap: round; | Statement / continuation | Contributes stroke-linecap: round; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 285 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 286 | .pviz__joint { | Statement / continuation | Contributes .pviz__joint { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 287 | stroke: none; | Statement / continuation | Contributes stroke: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 288 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 289 | .pviz__zone { | Statement / continuation | Contributes .pviz__zone { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 290 | stroke: none; | Statement / continuation | Contributes stroke: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 291 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 292 | .pviz__zone--warning { | Statement / continuation | Contributes .pviz__zone--warning { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 293 | fill: var(--viz-zone-caution); | Statement / continuation | Contributes fill: var(--viz-zone-caution); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 294 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 295 | .pviz__zone--caution { | Statement / continuation | Contributes .pviz__zone--caution { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 296 | fill: var(--viz-zone-slow); | Statement / continuation | Contributes fill: var(--viz-zone-slow); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 297 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 298 | .pviz__zone--safe { | Statement / continuation | Contributes .pviz__zone--safe { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 299 | fill: transparent; | Statement / continuation | Contributes fill: transparent; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 300 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 301 | .pviz__waiting { | Statement / continuation | Contributes .pviz__waiting { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 302 | max-width: 46ch; | Statement / continuation | Contributes max-width: 46ch; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 303 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 304 | padding: var(--space-4); | Statement / continuation | Contributes padding: var(--space-4); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 305 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 306 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 307 | text-align: center; | Statement / continuation | Contributes text-align: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 308 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 309 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 310 | /* ---- Depth legend ---- */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 311 | .pdepth__legend { | Statement / continuation | Contributes .pdepth__legend { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 312 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 313 | flex-direction: column; | Statement / continuation | Contributes flex-direction: column; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 314 | align-self: stretch; | Statement / continuation | Contributes align-self: stretch; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 315 | justify-content: space-between; | Statement / continuation | Contributes justify-content: space-between; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 316 | gap: 10px; | Statement / continuation | Contributes gap: 10px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 317 | padding: 8px 0; | Statement / continuation | Contributes padding: 8px 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 318 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 319 | .pdepth__layers { | Statement / continuation | Contributes .pdepth__layers { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 320 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 321 | gap: 6px; | Statement / continuation | Contributes gap: 6px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 322 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 323 | padding: 8px 12px; | Statement / continuation | Contributes padding: 8px 12px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 324 | border: 1px solid var(--border-strong); | Statement / continuation | Contributes border: 1px solid var(--border-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 325 | border-radius: var(--radius-sm); | Statement / continuation | Contributes border-radius: var(--radius-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 326 | background: var(--scrim); | Statement / continuation | Contributes background: var(--scrim); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 327 | list-style: none; | Statement / continuation | Contributes list-style: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 328 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 329 | .pradio { | Statement / continuation | Contributes .pradio { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 330 | position: relative; | Statement / continuation | Contributes position: relative; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 331 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 332 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 333 | gap: 8px; | Statement / continuation | Contributes gap: 8px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 334 | color: var(--on-scrim); | Statement / continuation | Contributes color: var(--on-scrim); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 335 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 336 | white-space: nowrap; | Statement / continuation | Contributes white-space: nowrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 337 | cursor: pointer; | Statement / continuation | Contributes cursor: pointer; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 338 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 339 | .pradio input { | Statement / continuation | Contributes .pradio input { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 340 | position: absolute; | Statement / continuation | Contributes position: absolute; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 341 | opacity: 0; | Statement / continuation | Contributes opacity: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 342 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 343 | .pradio__dot { | Statement / continuation | Contributes .pradio__dot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 344 | width: 12px; | Statement / continuation | Contributes width: 12px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 345 | height: 12px; | Statement / continuation | Contributes height: 12px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 346 | border: 2px solid var(--text-muted); | Statement / continuation | Contributes border: 2px solid var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 347 | border-radius: 50%; | Statement / continuation | Contributes border-radius: 50%; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 348 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 349 | .pradio input:checked + .pradio__dot { | Statement / continuation | Contributes .pradio input:checked + .pradio__dot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 350 | border-color: var(--accent); | Statement / continuation | Contributes border-color: var(--accent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 351 | background: radial-gradient(circle, var(--accent) 45%, transparent 50%); | Statement / continuation | Contributes background: radial-gradient(circle, var(--accent) 45%, transparent 50%); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 352 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 353 | .pradio input:focus-visible + .pradio__dot { | Statement / continuation | Contributes .pradio input:focus-visible + .pradio__dot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 354 | outline: var(--focus-ring-width) solid var(--focus-ring); | Statement / continuation | Contributes outline: var(--focus-ring-width) solid var(--focus-ring); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 355 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 356 | .pradio--na { | Statement / continuation | Contributes .pradio--na { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 357 | color: var(--text-faint); | Statement / continuation | Contributes color: var(--text-faint); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 358 | cursor: not-allowed; | Statement / continuation | Contributes cursor: not-allowed; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 359 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 360 | .pdepth__scale { | Statement / continuation | Contributes .pdepth__scale { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 361 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 362 | flex: 1; | Statement / continuation | Contributes flex: 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 363 | min-height: 90px; | Statement / continuation | Contributes min-height: 90px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 364 | grid-template-rows: auto 1fr; | Statement / continuation | Contributes grid-template-rows: auto 1fr; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 365 | gap: 6px; | Statement / continuation | Contributes gap: 6px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 366 | color: var(--text); | Statement / continuation | Contributes color: var(--text); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 367 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 368 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 369 | .pdepth__scale-body { | Statement / continuation | Contributes .pdepth__scale-body { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 370 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 371 | min-height: 0; | Statement / continuation | Contributes min-height: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 372 | gap: 6px; | Statement / continuation | Contributes gap: 6px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 373 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 374 | .pdepth__scale-bar { | Statement / continuation | Contributes .pdepth__scale-bar { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 375 | width: 14px; | Statement / continuation | Contributes width: 14px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 376 | border-radius: 2px; | Statement / continuation | Contributes border-radius: 2px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 377 | background: linear-gradient(180deg, var(--viz-2), var(--viz-6), var(--viz-5), var(--viz-4), var(--viz-3)); | Statement / continuation | Contributes background: linear-gradient(180deg, var(--viz-2), var(--viz-6), var(--viz-5), var(--viz-4), var(--viz-3)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 378 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 379 | .pdepth__scale ol { | Statement / continuation | Contributes .pdepth__scale ol { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 380 | position: relative; | Statement / continuation | Contributes position: relative; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 381 | flex: 1; | Statement / continuation | Contributes flex: 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 382 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 383 | padding: 0; | Statement / continuation | Contributes padding: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 384 | list-style: none; | Statement / continuation | Contributes list-style: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 385 | font-variant-numeric: tabular-nums; | Statement / continuation | Contributes font-variant-numeric: tabular-nums; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 386 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 387 | .pdepth__scale li { | Statement / continuation | Contributes .pdepth__scale li { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 388 | position: absolute; | Statement / continuation | Contributes position: absolute; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 389 | top: var(--at); | Statement / continuation | Contributes top: var(--at); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 390 | transform: translateY(-50%); | Statement / continuation | Contributes transform: translateY(-50%); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 391 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 392 | .pdepth__zones { | Statement / continuation | Contributes .pdepth__zones { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 393 | position: absolute; | Statement / continuation | Contributes position: absolute; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 394 | bottom: 8px; | Statement / continuation | Contributes bottom: 8px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 395 | left: 12px; | Statement / continuation | Contributes left: 12px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 396 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 397 | gap: var(--space-3); | Statement / continuation | Contributes gap: var(--space-3); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 398 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 399 | .pdepth__zone { | Statement / continuation | Contributes .pdepth__zone { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 400 | padding: 2px 10px; | Statement / continuation | Contributes padding: 2px 10px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 401 | border-radius: var(--radius-sm); | Statement / continuation | Contributes border-radius: var(--radius-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 402 | background: var(--scrim); | Statement / continuation | Contributes background: var(--scrim); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 403 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 404 | font-weight: var(--fw-bold); | Statement / continuation | Contributes font-weight: var(--fw-bold); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 405 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 406 | .pdepth__zone--caution { | Statement / continuation | Contributes .pdepth__zone--caution { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 407 | color: var(--tone-error); | Statement / continuation | Contributes color: var(--tone-error); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 408 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 409 | .pdepth__zone--slow { | Statement / continuation | Contributes .pdepth__zone--slow { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 410 | color: var(--tone-warn); | Statement / continuation | Contributes color: var(--tone-warn); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 411 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 412 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 413 | /* ---- Cards ---- */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 414 | .pcard { | Statement / continuation | Contributes .pcard { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 415 | padding: 10px 14px; | Statement / continuation | Contributes padding: 10px 14px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 416 | overflow: hidden; | Statement / continuation | Contributes overflow: hidden; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 417 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 418 | .pcard__head { | Statement / continuation | Contributes .pcard__head { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 419 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 420 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 421 | gap: 10px; | Statement / continuation | Contributes gap: 10px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 422 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 423 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 424 | .pcard__head &gt; svg { | Statement / continuation | Contributes .pcard__head &gt; svg { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 425 | flex-shrink: 0; | Statement / continuation | Contributes flex-shrink: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 426 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 427 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 428 | .pcard__title { | Statement / continuation | Contributes .pcard__title { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 429 | min-width: 0; | Statement / continuation | Contributes min-width: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 430 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 431 | overflow: hidden; | Statement / continuation | Contributes overflow: hidden; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 432 | white-space: nowrap; | Statement / continuation | Contributes white-space: nowrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 433 | text-overflow: ellipsis; | Statement / continuation | Contributes text-overflow: ellipsis; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 434 | font-size: var(--fs-md); | Statement / continuation | Contributes font-size: var(--fs-md); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 435 | font-weight: var(--fw-bold); | Statement / continuation | Contributes font-weight: var(--fw-bold); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 436 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 437 | .pcard__body { | Statement / continuation | Contributes .pcard__body { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 438 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 439 | flex: 1; | Statement / continuation | Contributes flex: 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 440 | flex-direction: column; | Statement / continuation | Contributes flex-direction: column; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 441 | min-height: 0; | Statement / continuation | Contributes min-height: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 442 | margin-top: 8px; | Statement / continuation | Contributes margin-top: 8px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 443 | overflow: auto; | Statement / continuation | Contributes overflow: auto; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 444 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 445 | .pcard__note { | Statement / continuation | Contributes .pcard__note { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 446 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 447 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 448 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 449 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 450 | .pcard__note.tone-error { | Statement / continuation | Contributes .pcard__note.tone-error { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 451 | color: var(--tone); | Statement / continuation | Contributes color: var(--tone); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 452 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 453 | .pcard__hint { | Statement / continuation | Contributes .pcard__hint { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 454 | margin: 4px 0 0; | Statement / continuation | Contributes margin: 4px 0 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 455 | overflow: hidden; | Statement / continuation | Contributes overflow: hidden; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 456 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 457 | font-size: var(--fs-2xs); | Statement / continuation | Contributes font-size: var(--fs-2xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 458 | white-space: nowrap; | Statement / continuation | Contributes white-space: nowrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 459 | text-overflow: ellipsis; | Statement / continuation | Contributes text-overflow: ellipsis; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 460 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 461 | .pcard__hint a { | Statement / continuation | Contributes .pcard__hint a { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 462 | color: var(--accent-strong); | Statement / continuation | Contributes color: var(--accent-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 463 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 464 | .pcard__headline { | Statement / continuation | Contributes .pcard__headline { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 465 | margin: -4px 0 6px 30px; | Statement / continuation | Contributes margin: -4px 0 6px 30px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 466 | color: var(--text); | Statement / continuation | Contributes color: var(--text); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 467 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 468 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 469 | .pcard__headline b { | Statement / continuation | Contributes .pcard__headline b { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 470 | margin-right: 4px; | Statement / continuation | Contributes margin-right: 4px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 471 | color: var(--accent-strong); | Statement / continuation | Contributes color: var(--accent-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 472 | font-size: 24px; | Statement / continuation | Contributes font-size: 24px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 473 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 474 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 475 | .ppill { | Statement / continuation | Contributes .ppill { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 476 | display: inline-flex; | Statement / continuation | Contributes display: inline-flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 477 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 478 | gap: 6px; | Statement / continuation | Contributes gap: 6px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 479 | padding: 2px 10px; | Statement / continuation | Contributes padding: 2px 10px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 480 | border: 1px solid color-mix(in srgb, var(--tone) 70%, transparent); | Statement / continuation | Contributes border: 1px solid color-mix(in srgb, var(--tone) 70%, transparent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 481 | border-radius: var(--radius-sm); | Statement / continuation | Contributes border-radius: var(--radius-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 482 | background: color-mix(in srgb, var(--tone) 16%, transparent); | Statement / continuation | Contributes background: color-mix(in srgb, var(--tone) 16%, transparent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 483 | color: var(--tone); | Statement / continuation | Contributes color: var(--tone); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 484 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 485 | font-weight: var(--fw-bold); | Statement / continuation | Contributes font-weight: var(--fw-bold); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 486 | letter-spacing: 0.04em; | Statement / continuation | Contributes letter-spacing: 0.04em; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 487 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 488 | .ppill__dot { | Statement / continuation | Contributes .ppill__dot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 489 | width: 9px; | Statement / continuation | Contributes width: 9px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 490 | height: 9px; | Statement / continuation | Contributes height: 9px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 491 | border-radius: 50%; | Statement / continuation | Contributes border-radius: 50%; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 492 | background: var(--tone); | Statement / continuation | Contributes background: var(--tone); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 493 | box-shadow: 0 0 6px var(--tone); | Statement / continuation | Contributes box-shadow: 0 0 6px var(--tone); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 494 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 495 | .pcard__head .ppill { | Statement / continuation | Contributes .pcard__head .ppill { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 496 | flex-shrink: 0; | Statement / continuation | Contributes flex-shrink: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 497 | margin-left: auto; | Statement / continuation | Contributes margin-left: auto; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 498 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 499 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 500 | .prows { | Statement / continuation | Contributes .prows { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 501 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 502 | gap: 5px; | Statement / continuation | Contributes gap: 5px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 503 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 504 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 505 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 506 | .prows__row { | Statement / continuation | Contributes .prows__row { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 507 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 508 | grid-template-columns: minmax(0, 1fr) auto auto; | Statement / continuation | Contributes grid-template-columns: minmax(0, 1fr) auto auto; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 509 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 510 | gap: var(--space-3); | Statement / continuation | Contributes gap: var(--space-3); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 511 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 512 | .prows dt { | Statement / continuation | Contributes .prows dt { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 513 | overflow: hidden; | Statement / continuation | Contributes overflow: hidden; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 514 | color: var(--text); | Statement / continuation | Contributes color: var(--text); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 515 | white-space: nowrap; | Statement / continuation | Contributes white-space: nowrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 516 | text-overflow: ellipsis; | Statement / continuation | Contributes text-overflow: ellipsis; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 517 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 518 | .prows dd { | Statement / continuation | Contributes .prows dd { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 519 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 520 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 521 | font-variant-numeric: tabular-nums; | Statement / continuation | Contributes font-variant-numeric: tabular-nums; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 522 | text-align: right; | Statement / continuation | Contributes text-align: right; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 523 | white-space: nowrap; | Statement / continuation | Contributes white-space: nowrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 524 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 525 | .prows__extra { | Statement / continuation | Contributes .prows__extra { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 526 | min-width: 52px; | Statement / continuation | Contributes min-width: 52px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 527 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 528 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 529 | .plist { | Statement / continuation | Contributes .plist { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 530 | --dot: var(--tone-neutral); | Statement / continuation | Contributes --dot: var(--tone-neutral); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 531 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 532 | gap: 4px; | Statement / continuation | Contributes gap: 4px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 533 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 534 | padding: 6px 0 0; | Statement / continuation | Contributes padding: 6px 0 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 535 | border-top: 1px solid var(--border); | Statement / continuation | Contributes border-top: 1px solid var(--border); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 536 | list-style: none; | Statement / continuation | Contributes list-style: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 537 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 538 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 539 | .plist li { | Statement / continuation | Contributes .plist li { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 540 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 541 | grid-template-columns: auto minmax(0, 1fr) auto; | Statement / continuation | Contributes grid-template-columns: auto minmax(0, 1fr) auto; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 542 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 543 | gap: 8px; | Statement / continuation | Contributes gap: 8px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 544 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 545 | .plist__dot { | Statement / continuation | Contributes .plist__dot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 546 | width: 10px; | Statement / continuation | Contributes width: 10px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 547 | height: 10px; | Statement / continuation | Contributes height: 10px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 548 | border-radius: 50%; | Statement / continuation | Contributes border-radius: 50%; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 549 | background: var(--dot); | Statement / continuation | Contributes background: var(--dot); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 550 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 551 | .plist__name { | Statement / continuation | Contributes .plist__name { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 552 | overflow: hidden; | Statement / continuation | Contributes overflow: hidden; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 553 | white-space: nowrap; | Statement / continuation | Contributes white-space: nowrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 554 | text-overflow: ellipsis; | Statement / continuation | Contributes text-overflow: ellipsis; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 555 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 556 | .plist__value { | Statement / continuation | Contributes .plist__value { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 557 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 558 | font-variant-numeric: tabular-nums; | Statement / continuation | Contributes font-variant-numeric: tabular-nums; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 559 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 560 | .plist__others { | Statement / continuation | Contributes .plist__others { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 561 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 562 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 563 | .pface { | Statement / continuation | Contributes .pface { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 564 | width: 34px; | Statement / continuation | Contributes width: 34px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 565 | height: 34px; | Statement / continuation | Contributes height: 34px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 566 | border-radius: var(--radius-sm); | Statement / continuation | Contributes border-radius: var(--radius-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 567 | background: var(--face) center / cover; | Statement / continuation | Contributes background: var(--face) center / cover; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 568 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 569 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 570 | .pconf { | Statement / continuation | Contributes .pconf { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 571 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 572 | grid-template-columns: 1fr auto; | Statement / continuation | Contributes grid-template-columns: 1fr auto; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 573 | gap: 4px; | Statement / continuation | Contributes gap: 4px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 574 | margin-top: auto; | Statement / continuation | Contributes margin-top: auto; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 575 | padding-top: 8px; | Statement / continuation | Contributes padding-top: 8px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 576 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 577 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 578 | .pconf__value { | Statement / continuation | Contributes .pconf__value { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 579 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 580 | font-weight: var(--fw-bold); | Statement / continuation | Contributes font-weight: var(--fw-bold); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 581 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 582 | .pconf__bar { | Statement / continuation | Contributes .pconf__bar { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 583 | grid-column: 1 / -1; | Statement / continuation | Contributes grid-column: 1 / -1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 584 | height: 6px; | Statement / continuation | Contributes height: 6px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 585 | border-radius: var(--radius-pill); | Statement / continuation | Contributes border-radius: var(--radius-pill); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 586 | background: linear-gradient(90deg, var(--accent) 0 var(--pct), var(--bg-inset) var(--pct)); | Statement / continuation | Contributes background: linear-gradient(90deg, var(--accent) 0 var(--pct), var(--bg-inset) var(--pct)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 587 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 588 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 589 | .pzone { | Statement / continuation | Contributes .pzone { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 590 | font-variant-numeric: tabular-nums; | Statement / continuation | Contributes font-variant-numeric: tabular-nums; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 591 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 592 | .pzone--warning { | Statement / continuation | Contributes .pzone--warning { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 593 | color: var(--tone-error); | Statement / continuation | Contributes color: var(--tone-error); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 594 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 595 | .pzone--caution { | Statement / continuation | Contributes .pzone--caution { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 596 | color: var(--tone-warn); | Statement / continuation | Contributes color: var(--tone-warn); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 597 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 598 | .pzone--safe { | Statement / continuation | Contributes .pzone--safe { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 599 | color: var(--tone-ok); | Statement / continuation | Contributes color: var(--tone-ok); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 600 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 601 | .pzone--big { | Statement / continuation | Contributes .pzone--big { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 602 | font-size: var(--fs-lg); | Statement / continuation | Contributes font-size: var(--fs-lg); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 603 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 604 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 605 | .ptable { | Statement / continuation | Contributes .ptable { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 606 | width: 100%; | Statement / continuation | Contributes width: 100%; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 607 | border-collapse: collapse; | Statement / continuation | Contributes border-collapse: collapse; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 608 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 609 | font-variant-numeric: tabular-nums; | Statement / continuation | Contributes font-variant-numeric: tabular-nums; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 610 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 611 | .ptable th { | Statement / continuation | Contributes .ptable th { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 612 | padding: 4px; | Statement / continuation | Contributes padding: 4px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 613 | border-bottom: 1px solid var(--border-strong); | Statement / continuation | Contributes border-bottom: 1px solid var(--border-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 614 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 615 | font-weight: var(--fw-medium); | Statement / continuation | Contributes font-weight: var(--fw-medium); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 616 | text-align: left; | Statement / continuation | Contributes text-align: left; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 617 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 618 | .ptable td { | Statement / continuation | Contributes .ptable td { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 619 | padding: 5px 4px; | Statement / continuation | Contributes padding: 5px 4px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 620 | border-bottom: 1px solid var(--border); | Statement / continuation | Contributes border-bottom: 1px solid var(--border); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 621 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 622 | .ptable__zone { | Statement / continuation | Contributes .ptable__zone { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 623 | color: var(--zone); | Statement / continuation | Contributes color: var(--zone); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 624 | font-weight: var(--fw-bold); | Statement / continuation | Contributes font-weight: var(--fw-bold); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 625 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 626 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 627 | /* ---- Small windows: stack and scroll ---- */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 628 | @media (max-width: 1400px), (max-height: 760px) { | Statement / continuation | Contributes @media (max-width: 1400px), (max-height: 760px) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 629 | .page.perception { | Statement / continuation | Contributes .page.perception { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 630 | height: auto; | Statement / continuation | Contributes height: auto; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 631 | min-height: 0; | Statement / continuation | Contributes min-height: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 632 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 633 | .perception__header { | Statement / continuation | Contributes .perception__header { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 634 | flex-wrap: wrap; | Statement / continuation | Contributes flex-wrap: wrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 635 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 636 | .perception__header .page-header__subtitle { | Statement / continuation | Contributes .perception__header .page-header__subtitle { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 637 | white-space: normal; | Statement / continuation | Contributes white-space: normal; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 638 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 639 | .perception__tools { | Statement / continuation | Contributes .perception__tools { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 640 | flex-wrap: wrap; | Statement / continuation | Contributes flex-wrap: wrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 641 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 642 | .perception__body, | Statement / continuation | Contributes .perception__body, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 643 | .perception__body--color, | Statement / continuation | Contributes .perception__body--color, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 644 | .perception__body--depth { | Statement / continuation | Contributes .perception__body--depth { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 645 | grid-template-columns: minmax(0, 1fr); | Statement / continuation | Contributes grid-template-columns: minmax(0, 1fr); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 646 | grid-template-rows: none; | Statement / continuation | Contributes grid-template-rows: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 647 | grid-template-areas: none; | Statement / continuation | Contributes grid-template-areas: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 648 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 649 | .pstream--color, | Statement / continuation | Contributes .pstream--color, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 650 | .pstream--depth, | Statement / continuation | Contributes .pstream--depth, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 651 | .perception__side { | Statement / continuation | Contributes .perception__side { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 652 | grid-area: auto; | Statement / continuation | Contributes grid-area: auto; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 653 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 654 | .pstream__view { | Statement / continuation | Contributes .pstream__view { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 655 | min-height: 320px; | Statement / continuation | Contributes min-height: 320px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 656 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 657 | .perception__side { | Statement / continuation | Contributes .perception__side { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 658 | grid-template-rows: none; | Statement / continuation | Contributes grid-template-rows: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 659 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 660 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 661 | @media (max-width: 900px) { | Statement / continuation | Contributes @media (max-width: 900px) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 662 | .perception__row--2, | Statement / continuation | Contributes .perception__row--2, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 663 | .perception__row--3 { | Statement / continuation | Contributes .perception__row--3 { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 664 | grid-template-columns: minmax(0, 1fr); | Statement / continuation | Contributes grid-template-columns: minmax(0, 1fr); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 665 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 666 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-21889ce6e55c53"></a>

#### 10.630 Booster_T2/dashboard/frontend/src/styles/replay.css

- Package and format — · css · browser / Node.js build. 137 lines.
- Role replay — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```css
    1  /*
    2   * Replay page (Stage 29), 12-column grid:
    3   *   sessions (4) | session (4) | timeline (4)
    4   *   sessions (4) | recorded state (8)
    5   *   events (6)   | issues (6)
    6   */
    7  .replay__grid {
    8    display: grid;
    9    grid-template-columns: repeat(12, minmax(0, 1fr));
   10    grid-template-areas:
   11      "sessions sessions sessions sessions meta  meta  meta  meta  timeline timeline timeline timeline"
   12      "sessions sessions sessions sessions state state state state state    state    state    state"
   13      "events   events   events   events   events events issues issues issues issues issues issues";
   14    gap: var(--space-3);
   15    align-items: stretch;
   16  }
   17  .rp-sessions { grid-area: sessions; }
   18  .rp-meta { grid-area: meta; }
   19  .rp-timeline { grid-area: timeline; }
   20  .rp-state { grid-area: state; }
   21  .rp-events { grid-area: events; }
   22  .rp-issues { grid-area: issues; }
   23  
   24  .replay__banner {
   25    display: flex;
   26    align-items: center;
   27    gap: var(--space-2);
   28    margin-bottom: var(--space-3);
   29    padding: var(--space-2) var(--space-3);
   30    border: 1px dashed var(--tone-info);
   31    border-radius: var(--radius-sm);
   32    background: color-mix(in srgb, var(--tone-info) 10%, var(--bg-panel));
   33    font-size: var(--fs-sm);
   34  }
   35  .replay__empty,
   36  .replay__note {
   37    margin: 0 0 var(--space-2);
   38    font-size: var(--fs-sm);
   39  }
   40  .replay__sessions,
   41  .replay__events {
   42    margin: 0 0 var(--space-3);
   43    padding: 0;
   44    list-style: none;
   45    display: flex;
   46    flex-direction: column;
   47    gap: 2px;
   48  }
   49  .replay__session {
   50    display: grid;
   51    grid-template-columns: minmax(0, 1fr) auto auto;
   52    gap: var(--space-2);
   53    width: 100%;
   54    padding: 5px 6px;
   55    background: transparent;
   56    border: 1px solid transparent;
   57    border-radius: var(--radius-sm);
   58    color: var(--text);
   59    font: inherit;
   60    font-size: var(--fs-sm);
   61    text-align: left;
   62    cursor: pointer;
   63  }
   64  .replay__session:hover {
   65    background: var(--bg-hover);
   66  }
   67  .replay__session--on {
   68    border-color: var(--accent);
   69  }
   70  .replay__sid,
   71  .replay__payload {
   72    overflow: hidden;
   73    text-overflow: ellipsis;
   74    white-space: nowrap;
   75  }
   76  .replay__payload {
   77    max-width: 420px;
   78  }
   79  .replay__events li {
   80    display: grid;
   81    grid-template-columns: auto auto auto minmax(0, 1fr);
   82    gap: var(--space-2);
   83    align-items: center;
   84    font-size: var(--fs-sm);
   85  }
   86  .replay__import {
   87    display: flex;
   88    flex-direction: column;
   89    gap: var(--space-2);
   90    padding-top: var(--space-2);
   91    border-top: 1px solid var(--border);
   92    font-size: var(--fs-sm);
   93  }
   94  .replay__importrobot {
   95    display: flex;
   96    flex-wrap: wrap;
   97    gap: var(--space-2);
   98    align-items: center;
   99  }
  100  .replay__controls {
  101    display: flex;
  102    flex-wrap: wrap;
  103    align-items: center;
  104    gap: var(--space-2);
  105    margin-bottom: var(--space-2);
  106  }
  107  .replay__rate {
  108    display: inline-flex;
  109    gap: var(--space-1);
  110    align-items: center;
  111    font-size: var(--fs-sm);
  112  }
  113  .replay__time {
  114    margin-left: auto;
  115    font-size: var(--fs-sm);
  116  }
  117  .replay__seek {
  118    width: 100%;
  119    accent-color: var(--accent);
  120  }
  121  
  122  @media (max-width: 1400px) {
  123    .replay__grid {
  124      grid-template-columns: repeat(2, minmax(0, 1fr));
  125      grid-template-areas:
  126        "sessions meta"
  127        "timeline timeline"
  128        "state    state"
  129        "events   issues";
  130    }
  131  }
  132  @media (max-width: 900px) {
  133    .replay__grid {
  134      grid-template-columns: minmax(0, 1fr);
  135      grid-template-areas: "sessions" "meta" "timeline" "state" "events" "issues";
  136    }
  137  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Replay page (Stage 29), 12-column grid: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | *   sessions (4) \| session (4) \| timeline (4) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | *   sessions (4) \| recorded state (8) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | *   events (6)   \| issues (6) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | .replay__grid { | Statement / continuation | Contributes .replay__grid { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | grid-template-columns: repeat(12, minmax(0, 1fr)); | Statement / continuation | Contributes grid-template-columns: repeat(12, minmax(0, 1fr)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | grid-template-areas: | Statement / continuation | Contributes grid-template-areas: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | "sessions sessions sessions sessions meta  meta  meta  meta  timeline timeline timeline timeline" | Statement / continuation | Contributes "sessions sessions sessions sessions meta meta meta meta timeline timeline timeline timeline" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | "sessions sessions sessions sessions state state state state state    state    state    state" | Statement / continuation | Contributes "sessions sessions sessions sessions state state state state state state state state" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | "events   events   events   events   events events issues issues issues issues issues issues"; | Statement / continuation | Contributes "events events events events events events issues issues issues issues issues issues"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | gap: var(--space-3); | Statement / continuation | Contributes gap: var(--space-3); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | align-items: stretch; | Statement / continuation | Contributes align-items: stretch; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | .rp-sessions { grid-area: sessions; } | Statement / continuation | Contributes .rp-sessions { grid-area: sessions; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | .rp-meta { grid-area: meta; } | Statement / continuation | Contributes .rp-meta { grid-area: meta; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | .rp-timeline { grid-area: timeline; } | Statement / continuation | Contributes .rp-timeline { grid-area: timeline; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | .rp-state { grid-area: state; } | Statement / continuation | Contributes .rp-state { grid-area: state; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | .rp-events { grid-area: events; } | Statement / continuation | Contributes .rp-events { grid-area: events; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | .rp-issues { grid-area: issues; } | Statement / continuation | Contributes .rp-issues { grid-area: issues; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | .replay__banner { | Statement / continuation | Contributes .replay__banner { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | gap: var(--space-2); | Statement / continuation | Contributes gap: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | margin-bottom: var(--space-3); | Statement / continuation | Contributes margin-bottom: var(--space-3); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | padding: var(--space-2) var(--space-3); | Statement / continuation | Contributes padding: var(--space-2) var(--space-3); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | border: 1px dashed var(--tone-info); | Statement / continuation | Contributes border: 1px dashed var(--tone-info); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | border-radius: var(--radius-sm); | Statement / continuation | Contributes border-radius: var(--radius-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | background: color-mix(in srgb, var(--tone-info) 10%, var(--bg-panel)); | Statement / continuation | Contributes background: color-mix(in srgb, var(--tone-info) 10%, var(--bg-panel)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | .replay__empty, | Statement / continuation | Contributes .replay__empty, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | .replay__note { | Statement / continuation | Contributes .replay__note { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | margin: 0 0 var(--space-2); | Statement / continuation | Contributes margin: 0 0 var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 | .replay__sessions, | Statement / continuation | Contributes .replay__sessions, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | .replay__events { | Statement / continuation | Contributes .replay__events { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | margin: 0 0 var(--space-3); | Statement / continuation | Contributes margin: 0 0 var(--space-3); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | padding: 0; | Statement / continuation | Contributes padding: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | list-style: none; | Statement / continuation | Contributes list-style: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | flex-direction: column; | Statement / continuation | Contributes flex-direction: column; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | gap: 2px; | Statement / continuation | Contributes gap: 2px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | .replay__session { | Statement / continuation | Contributes .replay__session { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | grid-template-columns: minmax(0, 1fr) auto auto; | Statement / continuation | Contributes grid-template-columns: minmax(0, 1fr) auto auto; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | gap: var(--space-2); | Statement / continuation | Contributes gap: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | width: 100%; | Statement / continuation | Contributes width: 100%; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | padding: 5px 6px; | Statement / continuation | Contributes padding: 5px 6px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | background: transparent; | Statement / continuation | Contributes background: transparent; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | border: 1px solid transparent; | Statement / continuation | Contributes border: 1px solid transparent; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | border-radius: var(--radius-sm); | Statement / continuation | Contributes border-radius: var(--radius-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | color: var(--text); | Statement / continuation | Contributes color: var(--text); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | font: inherit; | Statement / continuation | Contributes font: inherit; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | text-align: left; | Statement / continuation | Contributes text-align: left; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | cursor: pointer; | Statement / continuation | Contributes cursor: pointer; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | .replay__session:hover { | Statement / continuation | Contributes .replay__session:hover { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | background: var(--bg-hover); | Statement / continuation | Contributes background: var(--bg-hover); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | .replay__session--on { | Statement / continuation | Contributes .replay__session--on { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | border-color: var(--accent); | Statement / continuation | Contributes border-color: var(--accent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | .replay__sid, | Statement / continuation | Contributes .replay__sid, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | .replay__payload { | Statement / continuation | Contributes .replay__payload { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | overflow: hidden; | Statement / continuation | Contributes overflow: hidden; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | text-overflow: ellipsis; | Statement / continuation | Contributes text-overflow: ellipsis; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | white-space: nowrap; | Statement / continuation | Contributes white-space: nowrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | .replay__payload { | Statement / continuation | Contributes .replay__payload { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | max-width: 420px; | Statement / continuation | Contributes max-width: 420px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 | .replay__events li { | Statement / continuation | Contributes .replay__events li { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | grid-template-columns: auto auto auto minmax(0, 1fr); | Statement / continuation | Contributes grid-template-columns: auto auto auto minmax(0, 1fr); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | gap: var(--space-2); | Statement / continuation | Contributes gap: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 | .replay__import { | Statement / continuation | Contributes .replay__import { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | flex-direction: column; | Statement / continuation | Contributes flex-direction: column; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | gap: var(--space-2); | Statement / continuation | Contributes gap: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | padding-top: var(--space-2); | Statement / continuation | Contributes padding-top: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | border-top: 1px solid var(--border); | Statement / continuation | Contributes border-top: 1px solid var(--border); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 | .replay__importrobot { | Statement / continuation | Contributes .replay__importrobot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | flex-wrap: wrap; | Statement / continuation | Contributes flex-wrap: wrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | gap: var(--space-2); | Statement / continuation | Contributes gap: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 100 | .replay__controls { | Statement / continuation | Contributes .replay__controls { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | flex-wrap: wrap; | Statement / continuation | Contributes flex-wrap: wrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | gap: var(--space-2); | Statement / continuation | Contributes gap: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | margin-bottom: var(--space-2); | Statement / continuation | Contributes margin-bottom: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 | .replay__rate { | Statement / continuation | Contributes .replay__rate { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | display: inline-flex; | Statement / continuation | Contributes display: inline-flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | gap: var(--space-1); | Statement / continuation | Contributes gap: var(--space-1); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 | .replay__time { | Statement / continuation | Contributes .replay__time { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | margin-left: auto; | Statement / continuation | Contributes margin-left: auto; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 117 | .replay__seek { | Statement / continuation | Contributes .replay__seek { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | width: 100%; | Statement / continuation | Contributes width: 100%; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | accent-color: var(--accent); | Statement / continuation | Contributes accent-color: var(--accent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | @media (max-width: 1400px) { | Statement / continuation | Contributes @media (max-width: 1400px) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | .replay__grid { | Statement / continuation | Contributes .replay__grid { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | grid-template-columns: repeat(2, minmax(0, 1fr)); | Statement / continuation | Contributes grid-template-columns: repeat(2, minmax(0, 1fr)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | grid-template-areas: | Statement / continuation | Contributes grid-template-areas: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | "sessions meta" | Statement / continuation | Contributes "sessions meta" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | "timeline timeline" | Statement / continuation | Contributes "timeline timeline" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | "state    state" | Statement / continuation | Contributes "state state" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | "events   issues"; | Statement / continuation | Contributes "events issues"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 | @media (max-width: 900px) { | Statement / continuation | Contributes @media (max-width: 900px) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | .replay__grid { | Statement / continuation | Contributes .replay__grid { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | grid-template-columns: minmax(0, 1fr); | Statement / continuation | Contributes grid-template-columns: minmax(0, 1fr); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | grid-template-areas: "sessions" "meta" "timeline" "state" "events" "issues"; | Statement / continuation | Contributes grid-template-areas: "sessions" "meta" "timeline" "state" "events" "issues"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 137 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-69cea12a03703b"></a>

#### 10.631 Booster_T2/dashboard/frontend/src/styles/robot-selector.css

- Package and format — · css · browser / Node.js build. 57 lines.
- Role robot selector — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```css
    1  /* Active-robot selector in the top-bar robot area (Stage 04). Three compact
    2   * lines fit the top bar: label, select (+ pending badge), maker · model. */
    3  .robot-selector {
    4    display: flex;
    5    flex-direction: column;
    6    justify-content: center;
    7    gap: 2px;
    8    min-width: 0;
    9    width: 100%;
   10  }
   11  
   12  .robot-selector__label {
   13    color: var(--text-muted);
   14    font-size: var(--fs-2xs);
   15    font-weight: var(--fw-medium);
   16    letter-spacing: 0.06em;
   17    text-transform: uppercase;
   18  }
   19  
   20  .robot-selector__row {
   21    display: flex;
   22    align-items: center;
   23    gap: var(--space-2);
   24    min-width: 0;
   25  }
   26  
   27  .robot-selector__select {
   28    width: auto;
   29    min-width: 132px;
   30    max-width: 100%;
   31    color: var(--text-strong);
   32    font-weight: var(--fw-bold);
   33  }
   34  
   35  .robot-selector__meta,
   36  .robot-selector__loading,
   37  .robot-selector__error,
   38  .robot-selector__problem {
   39    font-size: var(--fs-2xs);
   40    white-space: nowrap;
   41    overflow: hidden;
   42    text-overflow: ellipsis;
   43  }
   44  .robot-selector__meta,
   45  .robot-selector__loading {
   46    color: var(--text-muted);
   47  }
   48  .robot-selector__error,
   49  .robot-selector__problem {
   50    color: var(--tone-error);
   51  }
   52  .robot-selector--error {
   53    align-items: flex-start;
   54  }
   55  .robot-selector__retry {
   56    margin-top: 2px;
   57  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /* Active-robot selector in the top-bar robot area (Stage 04). Three compact | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * lines fit the top bar: label, select (+ pending badge), maker · model. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | .robot-selector { | Statement / continuation | Contributes .robot-selector { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | flex-direction: column; | Statement / continuation | Contributes flex-direction: column; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | justify-content: center; | Statement / continuation | Contributes justify-content: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | gap: 2px; | Statement / continuation | Contributes gap: 2px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | min-width: 0; | Statement / continuation | Contributes min-width: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | width: 100%; | Statement / continuation | Contributes width: 100%; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | .robot-selector__label { | Statement / continuation | Contributes .robot-selector__label { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | font-size: var(--fs-2xs); | Statement / continuation | Contributes font-size: var(--fs-2xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | font-weight: var(--fw-medium); | Statement / continuation | Contributes font-weight: var(--fw-medium); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | letter-spacing: 0.06em; | Statement / continuation | Contributes letter-spacing: 0.06em; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | text-transform: uppercase; | Statement / continuation | Contributes text-transform: uppercase; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | .robot-selector__row { | Statement / continuation | Contributes .robot-selector__row { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | gap: var(--space-2); | Statement / continuation | Contributes gap: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | min-width: 0; | Statement / continuation | Contributes min-width: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | .robot-selector__select { | Statement / continuation | Contributes .robot-selector__select { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | width: auto; | Statement / continuation | Contributes width: auto; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | min-width: 132px; | Statement / continuation | Contributes min-width: 132px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | max-width: 100%; | Statement / continuation | Contributes max-width: 100%; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | font-weight: var(--fw-bold); | Statement / continuation | Contributes font-weight: var(--fw-bold); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | .robot-selector__meta, | Statement / continuation | Contributes .robot-selector__meta, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | .robot-selector__loading, | Statement / continuation | Contributes .robot-selector__loading, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | .robot-selector__error, | Statement / continuation | Contributes .robot-selector__error, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | .robot-selector__problem { | Statement / continuation | Contributes .robot-selector__problem { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | font-size: var(--fs-2xs); | Statement / continuation | Contributes font-size: var(--fs-2xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | white-space: nowrap; | Statement / continuation | Contributes white-space: nowrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | overflow: hidden; | Statement / continuation | Contributes overflow: hidden; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | text-overflow: ellipsis; | Statement / continuation | Contributes text-overflow: ellipsis; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | .robot-selector__meta, | Statement / continuation | Contributes .robot-selector__meta, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | .robot-selector__loading { | Statement / continuation | Contributes .robot-selector__loading { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | .robot-selector__error, | Statement / continuation | Contributes .robot-selector__error, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | .robot-selector__problem { | Statement / continuation | Contributes .robot-selector__problem { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | color: var(--tone-error); | Statement / continuation | Contributes color: var(--tone-error); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 | .robot-selector--error { | Statement / continuation | Contributes .robot-selector--error { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | align-items: flex-start; | Statement / continuation | Contributes align-items: flex-start; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | .robot-selector__retry { | Statement / continuation | Contributes .robot-selector__retry { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | margin-top: 2px; | Statement / continuation | Contributes margin-top: 2px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-093503d3df958d"></a>

#### 10.632 Booster_T2/dashboard/frontend/src/styles/safety.css

- Package and format — · css · browser / Node.js build. 119 lines.
- Role safety — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```css
    1  /*
    2   * Safety page (Stage 24): observation and policy presentation.
    3   *   summary (12)
    4   *   commands (6)    | connection (6)
    5   *   physical (6)    | acceptance (6) / prerequisites (6)
    6   *   reported (6)    | issues (6)
    7   *   hazardous actions (12)
    8   */
    9  .safety__grid {
   10    display: grid;
   11    grid-template-columns: repeat(2, minmax(0, 1fr));
   12    grid-template-areas:
   13      "summary  summary"
   14      "commands connection"
   15      "physical acceptance"
   16      "physical prereq"
   17      "reported issues"
   18      "hazards  hazards";
   19    gap: var(--space-3);
   20    align-items: start;
   21  }
   22  .sf-summary { grid-area: summary; }
   23  .sf-commands { grid-area: commands; }
   24  .sf-connection { grid-area: connection; }
   25  .sf-physical { grid-area: physical; }
   26  .sf-acceptance { grid-area: acceptance; }
   27  .sf-prereq { grid-area: prereq; }
   28  .sf-reported { grid-area: reported; }
   29  .sf-issues { grid-area: issues; }
   30  .sf-hazards { grid-area: hazards; }
   31  
   32  .safety__statement {
   33    margin: 0 0 var(--space-3);
   34    font-size: var(--fs-sm);
   35    color: var(--text);
   36  }
   37  .safety__tiles {
   38    display: grid;
   39    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
   40    gap: var(--space-3);
   41  }
   42  .safety__tile {
   43    display: flex;
   44    flex-direction: column;
   45    align-items: flex-start;
   46    gap: 4px;
   47    padding: var(--space-2) var(--space-3);
   48    border: 1px solid var(--border);
   49    border-radius: var(--radius-sm);
   50    background: var(--bg-inset);
   51  }
   52  .safety__tile-label {
   53    font-size: var(--fs-sm);
   54    color: var(--text-strong);
   55    font-weight: 600;
   56  }
   57  .safety__tile-value {
   58    font-size: var(--fs-sm);
   59  }
   60  .safety__tile-note {
   61    font-size: var(--fs-xs);
   62  }
   63  .safety__counts {
   64    list-style: none;
   65    margin: var(--space-3) 0 0;
   66    padding: 0;
   67    display: flex;
   68    flex-wrap: wrap;
   69    gap: var(--space-4);
   70    font-size: var(--fs-sm);
   71    color: var(--text-muted);
   72  }
   73  .safety__counts strong {
   74    color: var(--text-strong);
   75  }
   76  .safety__facts td {
   77    vertical-align: top;
   78  }
   79  .safety__fact {
   80    color: var(--text-strong);
   81    white-space: nowrap;
   82  }
   83  .safety__source {
   84    white-space: nowrap;
   85  }
   86  .safety__source--unavailable {
   87    color: var(--text-muted);
   88    font-style: italic;
   89  }
   90  .safety__sim {
   91    color: var(--tone-mock);
   92  }
   93  .safety__empty,
   94  .safety__note {
   95    margin: 0 0 var(--space-2);
   96    font-size: var(--fs-sm);
   97  }
   98  .safety__issues {
   99    list-style: none;
  100    margin: 0;
  101    padding: 0;
  102    display: flex;
  103    flex-direction: column;
  104    gap: 6px;
  105    font-size: var(--fs-sm);
  106  }
  107  .safety__issues li {
  108    display: flex;
  109    align-items: center;
  110    gap: var(--space-2);
  111    flex-wrap: wrap;
  112  }
  113  
  114  @media (max-width: 1100px) {
  115    .safety__grid {
  116      grid-template-columns: minmax(0, 1fr);
  117      grid-template-areas: "summary" "commands" "connection" "physical" "acceptance" "prereq" "reported" "issues" "hazards";
  118    }
  119  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Safety page (Stage 24): observation and policy presentation. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | *   summary (12) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | *   commands (6)    \| connection (6) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | *   physical (6)    \| acceptance (6) / prerequisites (6) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | *   reported (6)    \| issues (6) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | *   hazardous actions (12) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 | .safety__grid { | Statement / continuation | Contributes .safety__grid { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | grid-template-columns: repeat(2, minmax(0, 1fr)); | Statement / continuation | Contributes grid-template-columns: repeat(2, minmax(0, 1fr)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | grid-template-areas: | Statement / continuation | Contributes grid-template-areas: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | "summary  summary" | Statement / continuation | Contributes "summary summary" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | "commands connection" | Statement / continuation | Contributes "commands connection" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | "physical acceptance" | Statement / continuation | Contributes "physical acceptance" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | "physical prereq" | Statement / continuation | Contributes "physical prereq" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | "reported issues" | Statement / continuation | Contributes "reported issues" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | "hazards  hazards"; | Statement / continuation | Contributes "hazards hazards"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | gap: var(--space-3); | Statement / continuation | Contributes gap: var(--space-3); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | align-items: start; | Statement / continuation | Contributes align-items: start; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | .sf-summary { grid-area: summary; } | Statement / continuation | Contributes .sf-summary { grid-area: summary; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | .sf-commands { grid-area: commands; } | Statement / continuation | Contributes .sf-commands { grid-area: commands; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | .sf-connection { grid-area: connection; } | Statement / continuation | Contributes .sf-connection { grid-area: connection; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | .sf-physical { grid-area: physical; } | Statement / continuation | Contributes .sf-physical { grid-area: physical; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | .sf-acceptance { grid-area: acceptance; } | Statement / continuation | Contributes .sf-acceptance { grid-area: acceptance; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | .sf-prereq { grid-area: prereq; } | Statement / continuation | Contributes .sf-prereq { grid-area: prereq; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | .sf-reported { grid-area: reported; } | Statement / continuation | Contributes .sf-reported { grid-area: reported; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | .sf-issues { grid-area: issues; } | Statement / continuation | Contributes .sf-issues { grid-area: issues; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | .sf-hazards { grid-area: hazards; } | Statement / continuation | Contributes .sf-hazards { grid-area: hazards; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | .safety__statement { | Statement / continuation | Contributes .safety__statement { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | margin: 0 0 var(--space-3); | Statement / continuation | Contributes margin: 0 0 var(--space-3); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | color: var(--text); | Statement / continuation | Contributes color: var(--text); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | .safety__tiles { | Statement / continuation | Contributes .safety__tiles { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); | Statement / continuation | Contributes grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | gap: var(--space-3); | Statement / continuation | Contributes gap: var(--space-3); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | .safety__tile { | Statement / continuation | Contributes .safety__tile { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | flex-direction: column; | Statement / continuation | Contributes flex-direction: column; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | align-items: flex-start; | Statement / continuation | Contributes align-items: flex-start; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | gap: 4px; | Statement / continuation | Contributes gap: 4px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | padding: var(--space-2) var(--space-3); | Statement / continuation | Contributes padding: var(--space-2) var(--space-3); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | border: 1px solid var(--border); | Statement / continuation | Contributes border: 1px solid var(--border); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | border-radius: var(--radius-sm); | Statement / continuation | Contributes border-radius: var(--radius-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | background: var(--bg-inset); | Statement / continuation | Contributes background: var(--bg-inset); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 | .safety__tile-label { | Statement / continuation | Contributes .safety__tile-label { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | font-weight: 600; | Statement / continuation | Contributes font-weight: 600; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | .safety__tile-value { | Statement / continuation | Contributes .safety__tile-value { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | .safety__tile-note { | Statement / continuation | Contributes .safety__tile-note { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | .safety__counts { | Statement / continuation | Contributes .safety__counts { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | list-style: none; | Statement / continuation | Contributes list-style: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | margin: var(--space-3) 0 0; | Statement / continuation | Contributes margin: var(--space-3) 0 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | padding: 0; | Statement / continuation | Contributes padding: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | flex-wrap: wrap; | Statement / continuation | Contributes flex-wrap: wrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | gap: var(--space-4); | Statement / continuation | Contributes gap: var(--space-4); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 | .safety__counts strong { | Statement / continuation | Contributes .safety__counts strong { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | .safety__facts td { | Statement / continuation | Contributes .safety__facts td { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | vertical-align: top; | Statement / continuation | Contributes vertical-align: top; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 | .safety__fact { | Statement / continuation | Contributes .safety__fact { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | white-space: nowrap; | Statement / continuation | Contributes white-space: nowrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 83 | .safety__source { | Statement / continuation | Contributes .safety__source { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | white-space: nowrap; | Statement / continuation | Contributes white-space: nowrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 | .safety__source--unavailable { | Statement / continuation | Contributes .safety__source--unavailable { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | font-style: italic; | Statement / continuation | Contributes font-style: italic; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 | .safety__sim { | Statement / continuation | Contributes .safety__sim { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | color: var(--tone-mock); | Statement / continuation | Contributes color: var(--tone-mock); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | .safety__empty, | Statement / continuation | Contributes .safety__empty, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | .safety__note { | Statement / continuation | Contributes .safety__note { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | margin: 0 0 var(--space-2); | Statement / continuation | Contributes margin: 0 0 var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 | .safety__issues { | Statement / continuation | Contributes .safety__issues { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | list-style: none; | Statement / continuation | Contributes list-style: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | padding: 0; | Statement / continuation | Contributes padding: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | flex-direction: column; | Statement / continuation | Contributes flex-direction: column; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | gap: 6px; | Statement / continuation | Contributes gap: 6px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 | .safety__issues li { | Statement / continuation | Contributes .safety__issues li { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | gap: var(--space-2); | Statement / continuation | Contributes gap: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | flex-wrap: wrap; | Statement / continuation | Contributes flex-wrap: wrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | @media (max-width: 1100px) { | Statement / continuation | Contributes @media (max-width: 1100px) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | .safety__grid { | Statement / continuation | Contributes .safety__grid { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | grid-template-columns: minmax(0, 1fr); | Statement / continuation | Contributes grid-template-columns: minmax(0, 1fr); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | grid-template-areas: "summary" "commands" "connection" "physical" "acceptance" "prereq" "reported" "issues" "hazards"; | Statement / continuation | Contributes grid-template-areas: "summary" "commands" "connection" "physical" "acceptance" "prereq" "reported" "issues" "hazards"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-a6d6d64c2a00d8"></a>

#### 10.633 Booster_T2/dashboard/frontend/src/styles/sensors.css

- Package and format — · css · browser / Node.js build. 571 lines.
- Role sensors — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```css
    1  /*
    2   * Sensors page (Stage 23, robot-neutral), 12-column grid:
    3   *   availability (6)           | freshness (6)
    4   *   joints (6)       | imu (3) | power (3)
    5   *   joints (6)       | temp (3)| network & compute (3)
    6   *   other (6)                  | cameras / depth / LiDAR / audio (6)
    7   * Details layout gives the joint table the full width.
    8   */
    9  .sensors__tool-label {
   10    font-size: var(--fs-sm);
   11    color: var(--text);
   12  }
   13  .segs {
   14    display: inline-flex;
   15  }
   16  .segs .seg {
   17    border-radius: 0;
   18    padding: 7px 16px;
   19  }
   20  .segs .seg:first-child {
   21    border-radius: var(--radius-sm) 0 0 var(--radius-sm);
   22  }
   23  .segs .seg:last-child {
   24    border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
   25  }
   26  .segs .seg + .seg {
   27    border-left: 0;
   28  }
   29  .sensors__tools .switch {
   30    margin: 0 var(--space-2);
   31  }
   32  .sensors__paused {
   33    padding: 6px var(--space-3);
   34    border: 1px solid color-mix(in srgb, var(--tone-stale) 45%, transparent);
   35    border-radius: var(--radius-sm);
   36    background: color-mix(in srgb, var(--tone-stale) 12%, transparent);
   37    color: var(--tone-stale);
   38    font-size: var(--fs-sm);
   39  }
   40  
   41  .sensors__grid {
   42    display: grid;
   43    grid-template-columns: repeat(12, minmax(0, 1fr));
   44    grid-template-areas:
   45      "summary summary summary summary summary summary sources sources sources sources sources sources"
   46      "joints  joints  joints  joints  joints  joints  imu     imu     imu     battery battery battery"
   47      "joints  joints  joints  joints  joints  joints  temp    temp    temp    net     net     net"
   48      "other   other   other   mic     mic     mic     inv     inv     inv     inv     inv     inv";
   49    gap: var(--space-3);
   50    align-items: stretch;
   51  }
   52  .sensors--details .sensors__grid {
   53    grid-template-areas:
   54      "summary summary summary summary summary summary sources sources sources sources sources sources"
   55      "joints  joints  joints  joints  joints  joints  joints  joints  joints  joints  joints  joints"
   56      "imu     imu     imu     imu     temp    temp    temp    temp    battery battery net     net"
   57      "other   other   other   mic     mic     mic     inv     inv     inv     inv     inv     inv";
   58  }
   59  .sa-summary { grid-area: summary; }
   60  .sa-sources { grid-area: sources; }
   61  .sa-imu { grid-area: imu; }
   62  .sa-joints { grid-area: joints; }
   63  .sa-battery { grid-area: battery; }
   64  .sa-temp { grid-area: temp; }
   65  .sa-net { grid-area: net; }
   66  .sa-other { grid-area: other; }
   67  .sa-inventory { grid-area: inv; }
   68  .sa-mic { grid-area: mic; }
   69  
   70  /* A group without values: its state and the backend's reason */
   71  .snotice {
   72    display: flex;
   73    flex-direction: column;
   74    gap: 4px;
   75    padding: var(--space-2) 0;
   76    font-size: var(--fs-sm);
   77  }
   78  .snotice__state {
   79    font-weight: 600;
   80  }
   81  .snotice__state.tone-neutral {
   82    color: var(--text-muted);
   83  }
   84  .snotice__reason {
   85    color: var(--text);
   86  }
   87  .snotice__devices {
   88    font-size: var(--fs-xs);
   89  }
   90  
   91  /* Availability summary */
   92  .ssum {
   93    display: flex;
   94    flex-direction: column;
   95    gap: var(--space-2);
   96  }
   97  .ssum__detail {
   98    margin: 0;
   99    font-size: var(--fs-sm);
  100  }
  101  .ssum__counts {
  102    list-style: none;
  103    margin: 0;
  104    padding: 0;
  105    display: flex;
  106    flex-wrap: wrap;
  107    gap: var(--space-2) var(--space-4);
  108    font-size: var(--fs-sm);
  109    color: var(--text-muted);
  110  }
  111  .ssum__counts strong {
  112    color: var(--text-strong);
  113  }
  114  .ssum__groups {
  115    list-style: none;
  116    margin: 0;
  117    padding: 0;
  118    display: grid;
  119    grid-template-columns: repeat(auto-fill, minmax(190px, 1fr));
  120    gap: 2px var(--space-4);
  121    font-size: var(--fs-sm);
  122  }
  123  .ssum__groups li {
  124    display: flex;
  125    justify-content: space-between;
  126    gap: var(--space-2);
  127  }
  128  .ssum__name {
  129    color: var(--text);
  130  }
  131  .sources__empty {
  132    margin: 0;
  133    font-size: var(--fs-sm);
  134  }
  135  
  136  /* Network & compute */
  137  .netc {
  138    display: flex;
  139    flex-direction: column;
  140    gap: var(--space-3);
  141  }
  142  .netc__head {
  143    display: flex;
  144    justify-content: space-between;
  145    align-items: center;
  146    font-size: var(--fs-sm);
  147  }
  148  .netc__title {
  149    color: var(--text-strong);
  150    font-weight: 600;
  151  }
  152  
  153  /* "No signal" frame body, shared by the Navigation and AI camera slots */
  154  .scam__empty {
  155    position: absolute;
  156    inset: 0;
  157    display: flex;
  158    flex-direction: column;
  159    align-items: center;
  160    justify-content: center;
  161    gap: 6px;
  162    color: var(--text-muted);
  163    font-size: var(--fs-xs);
  164    text-align: center;
  165  }
  166  
  167  /* IMU */
  168  .imu {
  169    display: grid;
  170    grid-template-columns: minmax(140px, 1fr) minmax(170px, 1.1fr);
  171    gap: var(--space-2);
  172    align-items: center;
  173  }
  174  .imu__view {
  175    width: 100%;
  176    max-height: 210px;
  177    overflow: visible;
  178  }
  179  .imu__face {
  180    fill: color-mix(in srgb, var(--text-muted) 16%, transparent);
  181    stroke: color-mix(in srgb, var(--text) 55%, transparent);
  182    stroke-width: 0.8;
  183  }
  184  .imu__axis {
  185    font-size: var(--fs-xs);
  186    font-weight: 600;
  187  }
  188  .imu__values {
  189    display: flex;
  190    flex-direction: column;
  191    gap: var(--space-2);
  192    min-width: 0;
  193  }
  194  .kv3 {
  195    display: grid;
  196    grid-template-columns: auto 1fr;
  197    margin: 0;
  198    font-size: var(--fs-sm);
  199  }
  200  .kv3 dt,
  201  .kv3 dd {
  202    margin: 0;
  203    padding: 3px 0;
  204  }
  205  .kv3 dt {
  206    color: var(--text-muted);
  207  }
  208  .kv3 dd {
  209    text-align: right;
  210    color: var(--text-strong);
  211  }
  212  .imu__table {
  213    width: 100%;
  214    border-collapse: collapse;
  215    font-size: var(--fs-sm);
  216  }
  217  .imu__table th {
  218    padding: 4px 0;
  219    color: var(--text-muted);
  220    font-size: var(--fs-xs);
  221    font-weight: 600;
  222    text-align: left;
  223    border-bottom: 1px solid var(--border);
  224  }
  225  .imu__table td {
  226    padding: 3px 0;
  227    color: var(--text-muted);
  228  }
  229  .imu__table td.mono {
  230    padding-right: var(--space-3);
  231    color: var(--text-strong);
  232    text-align: right;
  233  }
  234  
  235  /* Joint states */
  236  .joints {
  237    display: flex;
  238    flex-direction: column;
  239    gap: var(--space-2);
  240    min-height: 0;
  241  }
  242  .joints__stats {
  243    display: grid;
  244    grid-template-columns: repeat(2, minmax(0, 1fr));
  245    gap: 2px var(--space-4);
  246    margin: 0;
  247    font-size: var(--fs-sm);
  248  }
  249  .joints__stat {
  250    display: flex;
  251    justify-content: space-between;
  252    gap: var(--space-2);
  253  }
  254  .joints__stat dt {
  255    color: var(--text-muted);
  256  }
  257  .joints__stat dd {
  258    margin: 0;
  259    color: var(--text-strong);
  260    white-space: nowrap;
  261  }
  262  .joints__table {
  263    max-height: 168px;
  264    overflow-y: auto;
  265  }
  266  .joints__table--full {
  267    max-height: none;
  268  }
  269  .data-table--dense th,
  270  .data-table--dense td {
  271    padding: 3px 6px;
  272    font-size: var(--fs-xs);
  273  }
  274  .data-table--dense thead th {
  275    position: sticky;
  276    top: 0;
  277    background: var(--bg-panel);
  278  }
  279  .joints__name {
  280    max-width: 150px;
  281    overflow: hidden;
  282    text-overflow: ellipsis;
  283  }
  284  .joints__row--missing td {
  285    color: var(--text-muted);
  286  }
  287  .imu__noview {
  288    margin: 0;
  289    font-size: var(--fs-xs);
  290  }
  291  .imu__frame {
  292    font-size: var(--fs-xs);
  293  }
  294  
  295  /* Battery */
  296  .battery__kv {
  297    margin: 0;
  298    display: flex;
  299    flex-direction: column;
  300    gap: 5px;
  301    font-size: var(--fs-sm);
  302  }
  303  .battery__kv div {
  304    display: flex;
  305    justify-content: space-between;
  306  }
  307  .battery__kv dt {
  308    color: var(--text-muted);
  309  }
  310  .battery__kv dd {
  311    margin: 0;
  312  }
  313  
  314  /* Temperature */
  315  .temps {
  316    display: flex;
  317    flex-direction: column;
  318    gap: var(--space-2);
  319  }
  320  .temps__list {
  321    list-style: none;
  322    margin: 0;
  323    padding: 0;
  324    display: flex;
  325    flex-direction: column;
  326    gap: 7px;
  327  }
  328  .temps__list li {
  329    display: grid;
  330    grid-template-columns: 84px minmax(0, 1fr) 54px;
  331    align-items: center;
  332    gap: var(--space-2);
  333    font-size: var(--fs-sm);
  334  }
  335  .temps__value {
  336    text-align: right;
  337    color: var(--text-strong);
  338  }
  339  .bar {
  340    height: 7px;
  341    border-radius: 4px;
  342    background: var(--bg-inset);
  343    border: 1px solid var(--border);
  344    overflow: hidden;
  345  }
  346  .bar__fill {
  347    display: block;
  348    height: 100%;
  349    border-radius: 4px;
  350    background: var(--tone-ok);
  351  }
  352  .temps__note {
  353    margin: 0;
  354    font-size: var(--fs-xs);
  355  }
  356  
  357  /* Camera inventory + optional sensors + others */
  358  .sensors__table td:first-child {
  359    color: var(--text-strong);
  360  }
  361  .sensors__note {
  362    margin: var(--space-2) 0 0;
  363    font-size: var(--fs-xs);
  364  }
  365  .others__list {
  366    list-style: none;
  367    margin: 0;
  368    padding: 0;
  369    display: flex;
  370    flex-direction: column;
  371  }
  372  .others__list li {
  373    display: flex;
  374    align-items: center;
  375    gap: var(--space-2);
  376    min-height: 27px;
  377    font-size: var(--fs-sm);
  378    color: var(--text-muted);
  379  }
  380  .others__label {
  381    color: var(--text);
  382  }
  383  .others__value {
  384    margin-left: auto;
  385    font-size: var(--fs-xs);
  386    color: var(--text-muted);
  387  }
  388  .others__list .sdot {
  389    margin-left: auto;
  390    font-size: var(--fs-xs);
  391  }
  392  .others__value + .sdot {
  393    margin-left: var(--space-2);
  394  }
  395  
  396  /* Battery charge gauge */
  397  .battery__gauge {
  398    position: relative;
  399    height: 26px;
  400    margin-bottom: var(--space-3);
  401    overflow: hidden;
  402    border: 1px solid var(--border-strong);
  403    border-radius: var(--radius-sm);
  404    background: var(--bg-inset);
  405  }
  406  .battery__gauge--ok {
  407    --tone: var(--tone-ok);
  408  }
  409  .battery__gauge--warn {
  410    --tone: var(--tone-warn);
  411  }
  412  .battery__gauge--low {
  413    --tone: var(--tone-error);
  414  }
  415  .battery__gauge-fill {
  416    position: absolute;
  417    inset: 0 auto 0 0;
  418    width: var(--pct);
  419    background: color-mix(in srgb, var(--tone) 70%, transparent);
  420    transition: width var(--dur) var(--ease);
  421  }
  422  .battery__gauge-text {
  423    position: relative;
  424    display: grid;
  425    height: 100%;
  426    place-items: center;
  427    color: var(--text-strong);
  428    font-size: var(--fs-sm);
  429    font-weight: var(--fw-bold);
  430    font-variant-numeric: tabular-nums;
  431  }
  432  
  433  /* Compute load bars (dashboard computer when the robot reports none) */
  434  .netc__whose {
  435    margin: 0 0 var(--space-2);
  436    color: var(--text-muted);
  437    font-size: var(--fs-xs);
  438  }
  439  .netc__bars {
  440    display: grid;
  441    gap: 6px;
  442    margin-bottom: var(--space-2);
  443  }
  444  .netc__bar {
  445    display: grid;
  446    grid-template-columns: 78px minmax(60px, 1fr);
  447    grid-template-areas:
  448      "label track"
  449      ".     text";
  450    align-items: center;
  451    column-gap: var(--space-2);
  452    font-size: var(--fs-xs);
  453  }
  454  .netc__bar-label {
  455    grid-area: label;
  456    color: var(--text);
  457  }
  458  .netc__bar-track {
  459    position: relative;
  460    grid-area: track;
  461    height: 8px;
  462    overflow: hidden;
  463    border-radius: var(--radius-pill);
  464    background: var(--bg-inset);
  465  }
  466  .netc__bar-fill {
  467    position: absolute;
  468    inset: 0 auto 0 0;
  469    width: var(--pct);
  470    border-radius: var(--radius-pill);
  471    background: var(--accent);
  472    transition: width var(--dur) var(--ease);
  473  }
  474  .netc__bar--busy .netc__bar-fill {
  475    background: var(--tone-warn);
  476  }
  477  .netc__bar-text {
  478    grid-area: text;
  479    overflow: hidden;
  480    color: var(--text-muted);
  481    white-space: nowrap;
  482    text-overflow: ellipsis;
  483  }
  484  
  485  /* Inventory: one line per relayed stream */
  486  .sinv__device {
  487    display: block;
  488    white-space: nowrap;
  489  }
  490  
  491  /* Microphone */
  492  .mic {
  493    display: flex;
  494    flex-direction: column;
  495    gap: var(--space-2);
  496  }
  497  .mic__meter {
  498    position: relative;
  499    height: 12px;
  500    overflow: hidden;
  501    border-radius: var(--radius-pill);
  502    background: var(--bg-inset);
  503  }
  504  .mic__level {
  505    position: absolute;
  506    inset: 0 auto 0 0;
  507    width: var(--level);
  508    border-radius: var(--radius-pill);
  509    background: linear-gradient(90deg, var(--tone-ok), var(--tone-warn) 75%, var(--tone-error));
  510    transition: width var(--dur-fast) linear;
  511  }
  512  .mic__peak {
  513    position: absolute;
  514    top: 0;
  515    bottom: 0;
  516    left: var(--peak);
  517    width: 2px;
  518    background: var(--text-strong);
  519  }
  520  .mic__kv {
  521    display: grid;
  522    grid-template-columns: repeat(3, minmax(0, 1fr));
  523    gap: var(--space-2);
  524    margin: 0;
  525  }
  526  .mic__kv dt {
  527    color: var(--text-muted);
  528    font-size: var(--fs-xs);
  529  }
  530  .mic__kv dd {
  531    margin: 0;
  532    color: var(--text-strong);
  533    font-size: var(--fs-sm);
  534  }
  535  .mic__actions {
  536    display: flex;
  537    flex-wrap: wrap;
  538    align-items: center;
  539    gap: var(--space-2);
  540  }
  541  .mic__player {
  542    flex: 1;
  543    min-width: 180px;
  544    height: 32px;
  545  }
  546  .mic__detail {
  547    margin: 0;
  548    font-size: var(--fs-xs);
  549  }
  550  
  551  /* Responsive */
  552  @media (max-width: 1400px) {
  553    .sensors__grid,
  554    .sensors--details .sensors__grid {
  555      grid-template-columns: repeat(2, minmax(0, 1fr));
  556      grid-template-areas:
  557        "summary sources"
  558        "joints  joints"
  559        "imu     battery"
  560        "temp    net"
  561        "other   mic"
  562        "inv     inv";
  563    }
  564  }
  565  @media (max-width: 900px) {
  566    .sensors__grid,
  567    .sensors--details .sensors__grid {
  568      grid-template-columns: minmax(0, 1fr);
  569      grid-template-areas: "summary" "sources" "joints" "imu" "battery" "temp" "net" "other" "mic" "inv";
  570    }
  571  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Sensors page (Stage 23, robot-neutral), 12-column grid: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | *   availability (6)           \| freshness (6) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | *   joints (6)       \| imu (3) \| power (3) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | *   joints (6)       \| temp (3)\| network & compute (3) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | *   other (6)                  \| cameras / depth / LiDAR / audio (6) | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | * Details layout gives the joint table the full width. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 | .sensors__tool-label { | Statement / continuation | Contributes .sensors__tool-label { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | color: var(--text); | Statement / continuation | Contributes color: var(--text); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | .segs { | Statement / continuation | Contributes .segs { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | display: inline-flex; | Statement / continuation | Contributes display: inline-flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | .segs .seg { | Statement / continuation | Contributes .segs .seg { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | border-radius: 0; | Statement / continuation | Contributes border-radius: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | padding: 7px 16px; | Statement / continuation | Contributes padding: 7px 16px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | .segs .seg:first-child { | Statement / continuation | Contributes .segs .seg:first-child { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | border-radius: var(--radius-sm) 0 0 var(--radius-sm); | Statement / continuation | Contributes border-radius: var(--radius-sm) 0 0 var(--radius-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | .segs .seg:last-child { | Statement / continuation | Contributes .segs .seg:last-child { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | border-radius: 0 var(--radius-sm) var(--radius-sm) 0; | Statement / continuation | Contributes border-radius: 0 var(--radius-sm) var(--radius-sm) 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | .segs .seg + .seg { | Statement / continuation | Contributes .segs .seg + .seg { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | border-left: 0; | Statement / continuation | Contributes border-left: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | .sensors__tools .switch { | Statement / continuation | Contributes .sensors__tools .switch { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | margin: 0 var(--space-2); | Statement / continuation | Contributes margin: 0 var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | .sensors__paused { | Statement / continuation | Contributes .sensors__paused { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | padding: 6px var(--space-3); | Statement / continuation | Contributes padding: 6px var(--space-3); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | border: 1px solid color-mix(in srgb, var(--tone-stale) 45%, transparent); | Statement / continuation | Contributes border: 1px solid color-mix(in srgb, var(--tone-stale) 45%, transparent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | border-radius: var(--radius-sm); | Statement / continuation | Contributes border-radius: var(--radius-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | background: color-mix(in srgb, var(--tone-stale) 12%, transparent); | Statement / continuation | Contributes background: color-mix(in srgb, var(--tone-stale) 12%, transparent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | color: var(--tone-stale); | Statement / continuation | Contributes color: var(--tone-stale); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | .sensors__grid { | Statement / continuation | Contributes .sensors__grid { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | grid-template-columns: repeat(12, minmax(0, 1fr)); | Statement / continuation | Contributes grid-template-columns: repeat(12, minmax(0, 1fr)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | grid-template-areas: | Statement / continuation | Contributes grid-template-areas: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | "summary summary summary summary summary summary sources sources sources sources sources sources" | Statement / continuation | Contributes "summary summary summary summary summary summary sources sources sources sources sources sources" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | "joints  joints  joints  joints  joints  joints  imu     imu     imu     battery battery battery" | Statement / continuation | Contributes "joints joints joints joints joints joints imu imu imu battery battery battery" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | "joints  joints  joints  joints  joints  joints  temp    temp    temp    net     net     net" | Statement / continuation | Contributes "joints joints joints joints joints joints temp temp temp net net net" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | "other   other   other   mic     mic     mic     inv     inv     inv     inv     inv     inv"; | Statement / continuation | Contributes "other other other mic mic mic inv inv inv inv inv inv"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | gap: var(--space-3); | Statement / continuation | Contributes gap: var(--space-3); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | align-items: stretch; | Statement / continuation | Contributes align-items: stretch; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 | .sensors--details .sensors__grid { | Statement / continuation | Contributes .sensors--details .sensors__grid { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | grid-template-areas: | Statement / continuation | Contributes grid-template-areas: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | "summary summary summary summary summary summary sources sources sources sources sources sources" | Statement / continuation | Contributes "summary summary summary summary summary summary sources sources sources sources sources sources" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | "joints  joints  joints  joints  joints  joints  joints  joints  joints  joints  joints  joints" | Statement / continuation | Contributes "joints joints joints joints joints joints joints joints joints joints joints joints" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | "imu     imu     imu     imu     temp    temp    temp    temp    battery battery net     net" | Statement / continuation | Contributes "imu imu imu imu temp temp temp temp battery battery net net" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | "other   other   other   mic     mic     mic     inv     inv     inv     inv     inv     inv"; | Statement / continuation | Contributes "other other other mic mic mic inv inv inv inv inv inv"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 | .sa-summary { grid-area: summary; } | Statement / continuation | Contributes .sa-summary { grid-area: summary; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | .sa-sources { grid-area: sources; } | Statement / continuation | Contributes .sa-sources { grid-area: sources; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | .sa-imu { grid-area: imu; } | Statement / continuation | Contributes .sa-imu { grid-area: imu; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | .sa-joints { grid-area: joints; } | Statement / continuation | Contributes .sa-joints { grid-area: joints; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | .sa-battery { grid-area: battery; } | Statement / continuation | Contributes .sa-battery { grid-area: battery; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | .sa-temp { grid-area: temp; } | Statement / continuation | Contributes .sa-temp { grid-area: temp; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | .sa-net { grid-area: net; } | Statement / continuation | Contributes .sa-net { grid-area: net; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | .sa-other { grid-area: other; } | Statement / continuation | Contributes .sa-other { grid-area: other; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | .sa-inventory { grid-area: inv; } | Statement / continuation | Contributes .sa-inventory { grid-area: inv; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | .sa-mic { grid-area: mic; } | Statement / continuation | Contributes .sa-mic { grid-area: mic; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | /* A group without values: its state and the backend's reason */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 71 | .snotice { | Statement / continuation | Contributes .snotice { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | flex-direction: column; | Statement / continuation | Contributes flex-direction: column; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | gap: 4px; | Statement / continuation | Contributes gap: 4px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | padding: var(--space-2) 0; | Statement / continuation | Contributes padding: var(--space-2) 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 | .snotice__state { | Statement / continuation | Contributes .snotice__state { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | font-weight: 600; | Statement / continuation | Contributes font-weight: 600; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | .snotice__state.tone-neutral { | Statement / continuation | Contributes .snotice__state.tone-neutral { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 84 | .snotice__reason { | Statement / continuation | Contributes .snotice__reason { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | color: var(--text); | Statement / continuation | Contributes color: var(--text); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 | .snotice__devices { | Statement / continuation | Contributes .snotice__devices { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | /* Availability summary */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 92 | .ssum { | Statement / continuation | Contributes .ssum { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | flex-direction: column; | Statement / continuation | Contributes flex-direction: column; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | gap: var(--space-2); | Statement / continuation | Contributes gap: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 | .ssum__detail { | Statement / continuation | Contributes .ssum__detail { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 101 | .ssum__counts { | Statement / continuation | Contributes .ssum__counts { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | list-style: none; | Statement / continuation | Contributes list-style: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | padding: 0; | Statement / continuation | Contributes padding: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | flex-wrap: wrap; | Statement / continuation | Contributes flex-wrap: wrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | gap: var(--space-2) var(--space-4); | Statement / continuation | Contributes gap: var(--space-2) var(--space-4); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 | .ssum__counts strong { | Statement / continuation | Contributes .ssum__counts strong { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 | .ssum__groups { | Statement / continuation | Contributes .ssum__groups { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | list-style: none; | Statement / continuation | Contributes list-style: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | padding: 0; | Statement / continuation | Contributes padding: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | grid-template-columns: repeat(auto-fill, minmax(190px, 1fr)); | Statement / continuation | Contributes grid-template-columns: repeat(auto-fill, minmax(190px, 1fr)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | gap: 2px var(--space-4); | Statement / continuation | Contributes gap: 2px var(--space-4); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 123 | .ssum__groups li { | Statement / continuation | Contributes .ssum__groups li { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | justify-content: space-between; | Statement / continuation | Contributes justify-content: space-between; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | gap: var(--space-2); | Statement / continuation | Contributes gap: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 | .ssum__name { | Statement / continuation | Contributes .ssum__name { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | color: var(--text); | Statement / continuation | Contributes color: var(--text); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 | .sources__empty { | Statement / continuation | Contributes .sources__empty { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | /* Network & compute */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 137 | .netc { | Statement / continuation | Contributes .netc { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | flex-direction: column; | Statement / continuation | Contributes flex-direction: column; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 | gap: var(--space-3); | Statement / continuation | Contributes gap: var(--space-3); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 142 | .netc__head { | Statement / continuation | Contributes .netc__head { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | justify-content: space-between; | Statement / continuation | Contributes justify-content: space-between; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 146 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 148 | .netc__title { | Statement / continuation | Contributes .netc__title { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | font-weight: 600; | Statement / continuation | Contributes font-weight: 600; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | /* "No signal" frame body, shared by the Navigation and AI camera slots */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 154 | .scam__empty { | Statement / continuation | Contributes .scam__empty { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | position: absolute; | Statement / continuation | Contributes position: absolute; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | inset: 0; | Statement / continuation | Contributes inset: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 158 | flex-direction: column; | Statement / continuation | Contributes flex-direction: column; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | justify-content: center; | Statement / continuation | Contributes justify-content: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 161 | gap: 6px; | Statement / continuation | Contributes gap: 6px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | text-align: center; | Statement / continuation | Contributes text-align: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | /* IMU */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 168 | .imu { | Statement / continuation | Contributes .imu { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | grid-template-columns: minmax(140px, 1fr) minmax(170px, 1.1fr); | Statement / continuation | Contributes grid-template-columns: minmax(140px, 1fr) minmax(170px, 1.1fr); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | gap: var(--space-2); | Statement / continuation | Contributes gap: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 173 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 174 | .imu__view { | Statement / continuation | Contributes .imu__view { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 175 | width: 100%; | Statement / continuation | Contributes width: 100%; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | max-height: 210px; | Statement / continuation | Contributes max-height: 210px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | overflow: visible; | Statement / continuation | Contributes overflow: visible; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 179 | .imu__face { | Statement / continuation | Contributes .imu__face { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | fill: color-mix(in srgb, var(--text-muted) 16%, transparent); | Statement / continuation | Contributes fill: color-mix(in srgb, var(--text-muted) 16%, transparent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | stroke: color-mix(in srgb, var(--text) 55%, transparent); | Statement / continuation | Contributes stroke: color-mix(in srgb, var(--text) 55%, transparent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | stroke-width: 0.8; | Statement / continuation | Contributes stroke-width: 0.8; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 184 | .imu__axis { | Statement / continuation | Contributes .imu__axis { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 | font-weight: 600; | Statement / continuation | Contributes font-weight: 600; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 188 | .imu__values { | Statement / continuation | Contributes .imu__values { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | flex-direction: column; | Statement / continuation | Contributes flex-direction: column; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 | gap: var(--space-2); | Statement / continuation | Contributes gap: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 192 | min-width: 0; | Statement / continuation | Contributes min-width: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 194 | .kv3 { | Statement / continuation | Contributes .kv3 { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 195 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 196 | grid-template-columns: auto 1fr; | Statement / continuation | Contributes grid-template-columns: auto 1fr; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 200 | .kv3 dt, | Statement / continuation | Contributes .kv3 dt, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 201 | .kv3 dd { | Statement / continuation | Contributes .kv3 dd { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 202 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 203 | padding: 3px 0; | Statement / continuation | Contributes padding: 3px 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 204 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 205 | .kv3 dt { | Statement / continuation | Contributes .kv3 dt { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 206 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 208 | .kv3 dd { | Statement / continuation | Contributes .kv3 dd { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 209 | text-align: right; | Statement / continuation | Contributes text-align: right; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 210 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 211 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 212 | .imu__table { | Statement / continuation | Contributes .imu__table { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 | width: 100%; | Statement / continuation | Contributes width: 100%; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 214 | border-collapse: collapse; | Statement / continuation | Contributes border-collapse: collapse; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 217 | .imu__table th { | Statement / continuation | Contributes .imu__table th { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | padding: 4px 0; | Statement / continuation | Contributes padding: 4px 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 219 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 220 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 221 | font-weight: 600; | Statement / continuation | Contributes font-weight: 600; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | text-align: left; | Statement / continuation | Contributes text-align: left; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 223 | border-bottom: 1px solid var(--border); | Statement / continuation | Contributes border-bottom: 1px solid var(--border); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 224 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 225 | .imu__table td { | Statement / continuation | Contributes .imu__table td { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 226 | padding: 3px 0; | Statement / continuation | Contributes padding: 3px 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 227 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 229 | .imu__table td.mono { | Statement / continuation | Contributes .imu__table td.mono { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 230 | padding-right: var(--space-3); | Statement / continuation | Contributes padding-right: var(--space-3); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 231 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 232 | text-align: right; | Statement / continuation | Contributes text-align: right; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 233 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 234 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 235 | /* Joint states */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 236 | .joints { | Statement / continuation | Contributes .joints { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 238 | flex-direction: column; | Statement / continuation | Contributes flex-direction: column; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 239 | gap: var(--space-2); | Statement / continuation | Contributes gap: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 240 | min-height: 0; | Statement / continuation | Contributes min-height: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 241 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 242 | .joints__stats { | Statement / continuation | Contributes .joints__stats { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 243 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 244 | grid-template-columns: repeat(2, minmax(0, 1fr)); | Statement / continuation | Contributes grid-template-columns: repeat(2, minmax(0, 1fr)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 245 | gap: 2px var(--space-4); | Statement / continuation | Contributes gap: 2px var(--space-4); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 246 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 247 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 248 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 249 | .joints__stat { | Statement / continuation | Contributes .joints__stat { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 250 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 251 | justify-content: space-between; | Statement / continuation | Contributes justify-content: space-between; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 252 | gap: var(--space-2); | Statement / continuation | Contributes gap: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 253 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 254 | .joints__stat dt { | Statement / continuation | Contributes .joints__stat dt { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 255 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 256 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 257 | .joints__stat dd { | Statement / continuation | Contributes .joints__stat dd { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 258 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 259 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 260 | white-space: nowrap; | Statement / continuation | Contributes white-space: nowrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 261 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 262 | .joints__table { | Statement / continuation | Contributes .joints__table { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 263 | max-height: 168px; | Statement / continuation | Contributes max-height: 168px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 264 | overflow-y: auto; | Statement / continuation | Contributes overflow-y: auto; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 265 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 266 | .joints__table--full { | Statement / continuation | Contributes .joints__table--full { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 267 | max-height: none; | Statement / continuation | Contributes max-height: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 268 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 269 | .data-table--dense th, | Statement / continuation | Contributes .data-table--dense th, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 270 | .data-table--dense td { | Statement / continuation | Contributes .data-table--dense td { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 271 | padding: 3px 6px; | Statement / continuation | Contributes padding: 3px 6px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 272 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 273 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 274 | .data-table--dense thead th { | Statement / continuation | Contributes .data-table--dense thead th { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 275 | position: sticky; | Statement / continuation | Contributes position: sticky; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 276 | top: 0; | Statement / continuation | Contributes top: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 277 | background: var(--bg-panel); | Statement / continuation | Contributes background: var(--bg-panel); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 278 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 279 | .joints__name { | Statement / continuation | Contributes .joints__name { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 280 | max-width: 150px; | Statement / continuation | Contributes max-width: 150px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 281 | overflow: hidden; | Statement / continuation | Contributes overflow: hidden; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 282 | text-overflow: ellipsis; | Statement / continuation | Contributes text-overflow: ellipsis; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 283 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 284 | .joints__row--missing td { | Statement / continuation | Contributes .joints__row--missing td { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 285 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 286 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 287 | .imu__noview { | Statement / continuation | Contributes .imu__noview { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 288 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 289 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 290 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 291 | .imu__frame { | Statement / continuation | Contributes .imu__frame { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 292 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 293 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 294 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 295 | /* Battery */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 296 | .battery__kv { | Statement / continuation | Contributes .battery__kv { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 297 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 298 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 299 | flex-direction: column; | Statement / continuation | Contributes flex-direction: column; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 300 | gap: 5px; | Statement / continuation | Contributes gap: 5px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 301 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 302 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 303 | .battery__kv div { | Statement / continuation | Contributes .battery__kv div { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 304 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 305 | justify-content: space-between; | Statement / continuation | Contributes justify-content: space-between; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 306 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 307 | .battery__kv dt { | Statement / continuation | Contributes .battery__kv dt { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 308 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 309 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 310 | .battery__kv dd { | Statement / continuation | Contributes .battery__kv dd { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 311 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 312 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 313 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 314 | /* Temperature */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 315 | .temps { | Statement / continuation | Contributes .temps { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 316 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 317 | flex-direction: column; | Statement / continuation | Contributes flex-direction: column; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 318 | gap: var(--space-2); | Statement / continuation | Contributes gap: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 319 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 320 | .temps__list { | Statement / continuation | Contributes .temps__list { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 321 | list-style: none; | Statement / continuation | Contributes list-style: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 322 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 323 | padding: 0; | Statement / continuation | Contributes padding: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 324 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 325 | flex-direction: column; | Statement / continuation | Contributes flex-direction: column; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 326 | gap: 7px; | Statement / continuation | Contributes gap: 7px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 327 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 328 | .temps__list li { | Statement / continuation | Contributes .temps__list li { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 329 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 330 | grid-template-columns: 84px minmax(0, 1fr) 54px; | Statement / continuation | Contributes grid-template-columns: 84px minmax(0, 1fr) 54px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 331 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 332 | gap: var(--space-2); | Statement / continuation | Contributes gap: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 333 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 334 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 335 | .temps__value { | Statement / continuation | Contributes .temps__value { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 336 | text-align: right; | Statement / continuation | Contributes text-align: right; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 337 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 338 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 339 | .bar { | Statement / continuation | Contributes .bar { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 340 | height: 7px; | Statement / continuation | Contributes height: 7px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 341 | border-radius: 4px; | Statement / continuation | Contributes border-radius: 4px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 342 | background: var(--bg-inset); | Statement / continuation | Contributes background: var(--bg-inset); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 343 | border: 1px solid var(--border); | Statement / continuation | Contributes border: 1px solid var(--border); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 344 | overflow: hidden; | Statement / continuation | Contributes overflow: hidden; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 345 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 346 | .bar__fill { | Statement / continuation | Contributes .bar__fill { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 347 | display: block; | Statement / continuation | Contributes display: block; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 348 | height: 100%; | Statement / continuation | Contributes height: 100%; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 349 | border-radius: 4px; | Statement / continuation | Contributes border-radius: 4px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 350 | background: var(--tone-ok); | Statement / continuation | Contributes background: var(--tone-ok); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 351 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 352 | .temps__note { | Statement / continuation | Contributes .temps__note { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 353 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 354 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 355 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 356 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 357 | /* Camera inventory + optional sensors + others */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 358 | .sensors__table td:first-child { | Statement / continuation | Contributes .sensors__table td:first-child { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 359 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 360 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 361 | .sensors__note { | Statement / continuation | Contributes .sensors__note { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 362 | margin: var(--space-2) 0 0; | Statement / continuation | Contributes margin: var(--space-2) 0 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 363 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 364 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 365 | .others__list { | Statement / continuation | Contributes .others__list { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 366 | list-style: none; | Statement / continuation | Contributes list-style: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 367 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 368 | padding: 0; | Statement / continuation | Contributes padding: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 369 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 370 | flex-direction: column; | Statement / continuation | Contributes flex-direction: column; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 371 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 372 | .others__list li { | Statement / continuation | Contributes .others__list li { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 373 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 374 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 375 | gap: var(--space-2); | Statement / continuation | Contributes gap: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 376 | min-height: 27px; | Statement / continuation | Contributes min-height: 27px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 377 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 378 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 379 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 380 | .others__label { | Statement / continuation | Contributes .others__label { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 381 | color: var(--text); | Statement / continuation | Contributes color: var(--text); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 382 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 383 | .others__value { | Statement / continuation | Contributes .others__value { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 384 | margin-left: auto; | Statement / continuation | Contributes margin-left: auto; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 385 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 386 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 387 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 388 | .others__list .sdot { | Statement / continuation | Contributes .others__list .sdot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 389 | margin-left: auto; | Statement / continuation | Contributes margin-left: auto; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 390 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 391 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 392 | .others__value + .sdot { | Statement / continuation | Contributes .others__value + .sdot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 393 | margin-left: var(--space-2); | Statement / continuation | Contributes margin-left: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 394 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 395 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 396 | /* Battery charge gauge */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 397 | .battery__gauge { | Statement / continuation | Contributes .battery__gauge { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 398 | position: relative; | Statement / continuation | Contributes position: relative; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 399 | height: 26px; | Statement / continuation | Contributes height: 26px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 400 | margin-bottom: var(--space-3); | Statement / continuation | Contributes margin-bottom: var(--space-3); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 401 | overflow: hidden; | Statement / continuation | Contributes overflow: hidden; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 402 | border: 1px solid var(--border-strong); | Statement / continuation | Contributes border: 1px solid var(--border-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 403 | border-radius: var(--radius-sm); | Statement / continuation | Contributes border-radius: var(--radius-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 404 | background: var(--bg-inset); | Statement / continuation | Contributes background: var(--bg-inset); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 405 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 406 | .battery__gauge--ok { | Statement / continuation | Contributes .battery__gauge--ok { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 407 | --tone: var(--tone-ok); | Statement / continuation | Contributes --tone: var(--tone-ok); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 408 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 409 | .battery__gauge--warn { | Statement / continuation | Contributes .battery__gauge--warn { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 410 | --tone: var(--tone-warn); | Statement / continuation | Contributes --tone: var(--tone-warn); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 411 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 412 | .battery__gauge--low { | Statement / continuation | Contributes .battery__gauge--low { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 413 | --tone: var(--tone-error); | Statement / continuation | Contributes --tone: var(--tone-error); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 414 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 415 | .battery__gauge-fill { | Statement / continuation | Contributes .battery__gauge-fill { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 416 | position: absolute; | Statement / continuation | Contributes position: absolute; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 417 | inset: 0 auto 0 0; | Statement / continuation | Contributes inset: 0 auto 0 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 418 | width: var(--pct); | Statement / continuation | Contributes width: var(--pct); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 419 | background: color-mix(in srgb, var(--tone) 70%, transparent); | Statement / continuation | Contributes background: color-mix(in srgb, var(--tone) 70%, transparent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 420 | transition: width var(--dur) var(--ease); | Statement / continuation | Contributes transition: width var(--dur) var(--ease); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 421 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 422 | .battery__gauge-text { | Statement / continuation | Contributes .battery__gauge-text { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 423 | position: relative; | Statement / continuation | Contributes position: relative; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 424 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 425 | height: 100%; | Statement / continuation | Contributes height: 100%; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 426 | place-items: center; | Statement / continuation | Contributes place-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 427 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 428 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 429 | font-weight: var(--fw-bold); | Statement / continuation | Contributes font-weight: var(--fw-bold); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 430 | font-variant-numeric: tabular-nums; | Statement / continuation | Contributes font-variant-numeric: tabular-nums; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 431 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 432 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 433 | /* Compute load bars (dashboard computer when the robot reports none) */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 434 | .netc__whose { | Statement / continuation | Contributes .netc__whose { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 435 | margin: 0 0 var(--space-2); | Statement / continuation | Contributes margin: 0 0 var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 436 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 437 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 438 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 439 | .netc__bars { | Statement / continuation | Contributes .netc__bars { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 440 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 441 | gap: 6px; | Statement / continuation | Contributes gap: 6px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 442 | margin-bottom: var(--space-2); | Statement / continuation | Contributes margin-bottom: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 443 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 444 | .netc__bar { | Statement / continuation | Contributes .netc__bar { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 445 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 446 | grid-template-columns: 78px minmax(60px, 1fr); | Statement / continuation | Contributes grid-template-columns: 78px minmax(60px, 1fr); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 447 | grid-template-areas: | Statement / continuation | Contributes grid-template-areas: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 448 | "label track" | Statement / continuation | Contributes "label track" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 449 | ".     text"; | Statement / continuation | Contributes ". text"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 450 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 451 | column-gap: var(--space-2); | Statement / continuation | Contributes column-gap: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 452 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 453 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 454 | .netc__bar-label { | Statement / continuation | Contributes .netc__bar-label { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 455 | grid-area: label; | Statement / continuation | Contributes grid-area: label; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 456 | color: var(--text); | Statement / continuation | Contributes color: var(--text); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 457 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 458 | .netc__bar-track { | Statement / continuation | Contributes .netc__bar-track { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 459 | position: relative; | Statement / continuation | Contributes position: relative; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 460 | grid-area: track; | Statement / continuation | Contributes grid-area: track; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 461 | height: 8px; | Statement / continuation | Contributes height: 8px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 462 | overflow: hidden; | Statement / continuation | Contributes overflow: hidden; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 463 | border-radius: var(--radius-pill); | Statement / continuation | Contributes border-radius: var(--radius-pill); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 464 | background: var(--bg-inset); | Statement / continuation | Contributes background: var(--bg-inset); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 465 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 466 | .netc__bar-fill { | Statement / continuation | Contributes .netc__bar-fill { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 467 | position: absolute; | Statement / continuation | Contributes position: absolute; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 468 | inset: 0 auto 0 0; | Statement / continuation | Contributes inset: 0 auto 0 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 469 | width: var(--pct); | Statement / continuation | Contributes width: var(--pct); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 470 | border-radius: var(--radius-pill); | Statement / continuation | Contributes border-radius: var(--radius-pill); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 471 | background: var(--accent); | Statement / continuation | Contributes background: var(--accent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 472 | transition: width var(--dur) var(--ease); | Statement / continuation | Contributes transition: width var(--dur) var(--ease); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 473 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 474 | .netc__bar--busy .netc__bar-fill { | Statement / continuation | Contributes .netc__bar--busy .netc__bar-fill { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 475 | background: var(--tone-warn); | Statement / continuation | Contributes background: var(--tone-warn); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 476 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 477 | .netc__bar-text { | Statement / continuation | Contributes .netc__bar-text { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 478 | grid-area: text; | Statement / continuation | Contributes grid-area: text; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 479 | overflow: hidden; | Statement / continuation | Contributes overflow: hidden; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 480 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 481 | white-space: nowrap; | Statement / continuation | Contributes white-space: nowrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 482 | text-overflow: ellipsis; | Statement / continuation | Contributes text-overflow: ellipsis; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 483 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 484 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 485 | /* Inventory: one line per relayed stream */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 486 | .sinv__device { | Statement / continuation | Contributes .sinv__device { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 487 | display: block; | Statement / continuation | Contributes display: block; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 488 | white-space: nowrap; | Statement / continuation | Contributes white-space: nowrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 489 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 490 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 491 | /* Microphone */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 492 | .mic { | Statement / continuation | Contributes .mic { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 493 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 494 | flex-direction: column; | Statement / continuation | Contributes flex-direction: column; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 495 | gap: var(--space-2); | Statement / continuation | Contributes gap: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 496 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 497 | .mic__meter { | Statement / continuation | Contributes .mic__meter { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 498 | position: relative; | Statement / continuation | Contributes position: relative; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 499 | height: 12px; | Statement / continuation | Contributes height: 12px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 500 | overflow: hidden; | Statement / continuation | Contributes overflow: hidden; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 501 | border-radius: var(--radius-pill); | Statement / continuation | Contributes border-radius: var(--radius-pill); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 502 | background: var(--bg-inset); | Statement / continuation | Contributes background: var(--bg-inset); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 503 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 504 | .mic__level { | Statement / continuation | Contributes .mic__level { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 505 | position: absolute; | Statement / continuation | Contributes position: absolute; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 506 | inset: 0 auto 0 0; | Statement / continuation | Contributes inset: 0 auto 0 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 507 | width: var(--level); | Statement / continuation | Contributes width: var(--level); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 508 | border-radius: var(--radius-pill); | Statement / continuation | Contributes border-radius: var(--radius-pill); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 509 | background: linear-gradient(90deg, var(--tone-ok), var(--tone-warn) 75%, var(--tone-error)); | Statement / continuation | Contributes background: linear-gradient(90deg, var(--tone-ok), var(--tone-warn) 75%, var(--tone-error)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 510 | transition: width var(--dur-fast) linear; | Statement / continuation | Contributes transition: width var(--dur-fast) linear; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 511 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 512 | .mic__peak { | Statement / continuation | Contributes .mic__peak { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 513 | position: absolute; | Statement / continuation | Contributes position: absolute; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 514 | top: 0; | Statement / continuation | Contributes top: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 515 | bottom: 0; | Statement / continuation | Contributes bottom: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 516 | left: var(--peak); | Statement / continuation | Contributes left: var(--peak); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 517 | width: 2px; | Statement / continuation | Contributes width: 2px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 518 | background: var(--text-strong); | Statement / continuation | Contributes background: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 519 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 520 | .mic__kv { | Statement / continuation | Contributes .mic__kv { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 521 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 522 | grid-template-columns: repeat(3, minmax(0, 1fr)); | Statement / continuation | Contributes grid-template-columns: repeat(3, minmax(0, 1fr)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 523 | gap: var(--space-2); | Statement / continuation | Contributes gap: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 524 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 525 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 526 | .mic__kv dt { | Statement / continuation | Contributes .mic__kv dt { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 527 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 528 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 529 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 530 | .mic__kv dd { | Statement / continuation | Contributes .mic__kv dd { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 531 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 532 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 533 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 534 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 535 | .mic__actions { | Statement / continuation | Contributes .mic__actions { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 536 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 537 | flex-wrap: wrap; | Statement / continuation | Contributes flex-wrap: wrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 538 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 539 | gap: var(--space-2); | Statement / continuation | Contributes gap: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 540 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 541 | .mic__player { | Statement / continuation | Contributes .mic__player { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 542 | flex: 1; | Statement / continuation | Contributes flex: 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 543 | min-width: 180px; | Statement / continuation | Contributes min-width: 180px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 544 | height: 32px; | Statement / continuation | Contributes height: 32px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 545 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 546 | .mic__detail { | Statement / continuation | Contributes .mic__detail { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 547 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 548 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 549 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 550 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 551 | /* Responsive */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 552 | @media (max-width: 1400px) { | Statement / continuation | Contributes @media (max-width: 1400px) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 553 | .sensors__grid, | Statement / continuation | Contributes .sensors__grid, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 554 | .sensors--details .sensors__grid { | Statement / continuation | Contributes .sensors--details .sensors__grid { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 555 | grid-template-columns: repeat(2, minmax(0, 1fr)); | Statement / continuation | Contributes grid-template-columns: repeat(2, minmax(0, 1fr)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 556 | grid-template-areas: | Statement / continuation | Contributes grid-template-areas: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 557 | "summary sources" | Statement / continuation | Contributes "summary sources" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 558 | "joints  joints" | Statement / continuation | Contributes "joints joints" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 559 | "imu     battery" | Statement / continuation | Contributes "imu battery" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 560 | "temp    net" | Statement / continuation | Contributes "temp net" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 561 | "other   mic" | Statement / continuation | Contributes "other mic" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 562 | "inv     inv"; | Statement / continuation | Contributes "inv inv"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 563 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 564 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 565 | @media (max-width: 900px) { | Statement / continuation | Contributes @media (max-width: 900px) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 566 | .sensors__grid, | Statement / continuation | Contributes .sensors__grid, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 567 | .sensors--details .sensors__grid { | Statement / continuation | Contributes .sensors--details .sensors__grid { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 568 | grid-template-columns: minmax(0, 1fr); | Statement / continuation | Contributes grid-template-columns: minmax(0, 1fr); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 569 | grid-template-areas: "summary" "sources" "joints" "imu" "battery" "temp" "net" "other" "mic" "inv"; | Statement / continuation | Contributes grid-template-areas: "summary" "sources" "joints" "imu" "battery" "temp" "net" "other" "mic" "inv"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 570 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 571 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-32b948195124e3"></a>

#### 10.634 Booster_T2/dashboard/frontend/src/styles/settings.css

- Package and format — · css · browser / Node.js build. 68 lines.
- Role settings — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```css
    1  /* Settings cards use the shared palette for both themes. */
    2  .cfg__grid { display: grid; grid-template-columns: minmax(260px, 300px) minmax(0, 1fr); gap: var(--space-6); align-items: start; }
    3  .cfg__side, .cfg__main { display: flex; flex-direction: column; gap: var(--space-5); min-width: 0; }
    4  .cfg__side { position: sticky; top: var(--space-5); }
    5  .settings .panel { overflow: hidden; }
    6  .settings .panel__header { padding: var(--space-5) var(--space-5) var(--space-3); border-bottom: 1px solid var(--border-subtle); }
    7  .settings .panel__body { padding: var(--space-5); }
    8  .cfg__intro { margin: 0 0 var(--space-3); font-size: var(--fs-sm); line-height: 1.65; overflow-wrap: anywhere; }
    9  .cfg__section-intro, .cfg__save-state { display: flex; align-items: center; gap: var(--space-3); margin-bottom: var(--space-5); }
   10  .cfg__section-intro .cfg__intro { margin: 0; }
   11  .cfg__section-icon { display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0; width: 40px; height: 40px; border-radius: var(--radius-md); color: var(--accent-strong); background: color-mix(in srgb, var(--accent) 10%, var(--bg-panel)); border: 1px solid color-mix(in srgb, var(--accent) 22%, var(--border)); }
   12  .cfg-protected .cfg__section-icon { color: var(--text-muted); background: var(--bg-inset); border-color: var(--border); }
   13  .cfg__section-count { font-size: var(--fs-xs); color: var(--text-muted); }
   14  .cfg-changes { border-color: color-mix(in srgb, var(--accent) 30%, var(--border)); }
   15  .cfg__save-state strong { display: block; font-size: var(--fs-md); color: var(--text-strong); }
   16  .cfg__save-state .muted { display: block; margin-top: var(--space-1); font-size: var(--fs-xs); }
   17  .cfg__save-state:not(.cfg__save-state--pending) .cfg__section-icon { color: var(--tone-ok); background: color-mix(in srgb, var(--tone-ok) 8%, var(--bg-panel)); border-color: color-mix(in srgb, var(--tone-ok) 22%, var(--border)); }
   18  .cfg__actions { display: flex; flex-wrap: wrap; gap: var(--space-2); margin-bottom: var(--space-4); }
   19  .settings .mbtn { min-height: 36px; padding: var(--space-2) var(--space-3); border-radius: var(--radius-md); }
   20  .cfg-changes .mbtn--accent { flex: 1; }
   21  .cfg__result { margin: 0 0 var(--space-3); padding-left: var(--space-4); font-size: var(--fs-sm); overflow-wrap: anywhere; }
   22  .cfg__table { table-layout: fixed; }
   23  .cfg__table th:nth-child(1) { width: 27%; }
   24  .cfg__table th:nth-child(2) { width: 23%; }
   25  .cfg__table th:nth-child(3) { width: 15%; }
   26  .cfg__table th:nth-child(4) { width: 35%; }
   27  .settings .cfg__table th { padding: var(--space-3); text-align: left; background: var(--bg-inset); }
   28  .settings .cfg__table td { padding: var(--space-4) var(--space-3); vertical-align: top; text-align: left; white-space: normal; overflow-wrap: anywhere; line-height: 1.6; }
   29  .cfg__table tr:last-child td { border-bottom: 0; }
   30  .cfg__table .badge { margin: 2px 0; max-width: 100%; }
   31  .cfg__label { display: block; color: var(--text-strong); font-weight: var(--fw-medium); }
   32  .cfg__key, .cfg__configured, .cfg__note { display: block; font-size: var(--fs-xs); overflow-wrap: anywhere; }
   33  .cfg__key { margin-top: var(--space-1); }
   34  .cfg__configured { margin-top: var(--space-2); }
   35  .cfg__note { line-height: 1.6; }
   36  .cfg__note svg { vertical-align: -2px; margin-right: var(--space-1); }
   37  .cfg__edit { display: flex; flex-direction: column; gap: var(--space-2); font-size: var(--fs-sm); }
   38  .cfg__edit input[type="text"], .cfg__edit input[type="number"], .cfg__edit select { width: 100%; min-width: 0; min-height: 38px; padding: var(--space-2) var(--space-3); background: var(--bg-inset); border: 1px solid var(--border-strong); border-radius: var(--radius-md); color: var(--text); font: inherit; transition: border-color var(--dur-fast) var(--ease); }
   39  .cfg__edit input:hover, .cfg__edit select:hover { border-color: var(--accent); }
   40  .cfg__edit input:focus-visible, .cfg__edit select:focus-visible { outline: var(--focus-ring-width) solid var(--focus-ring); outline-offset: 2px; }
   41  .cfg__edit input[type="checkbox"] { appearance: none; width: 36px; height: 20px; margin: var(--space-1) 0; padding: 2px; border-radius: var(--radius-pill); background: var(--border-strong); cursor: pointer; }
   42  .cfg__edit input[type="checkbox"]::before { content: ""; display: block; width: 16px; height: 16px; border-radius: var(--radius-pill); background: var(--text-strong); transition: transform var(--dur-fast) var(--ease); }
   43  .cfg__edit input[type="checkbox"]:checked { background: var(--accent); }
   44  .cfg__edit input[type="checkbox"]:checked::before { transform: translateX(16px); background: var(--on-accent); }
   45  .cfg-persist > .panel__body > .cfg__edit { margin-top: var(--space-4); padding: var(--space-4); border: 1px dashed var(--border-strong); border-radius: var(--radius-md); background: var(--bg-inset); }
   46  .cfg__edit input[type="file"] { width: 100%; min-width: 0; color: var(--text-muted); font-size: var(--fs-xs); }
   47  .cfg__edit input[type="file"]::file-selector-button { padding: var(--space-2) var(--space-3); margin-right: var(--space-2); border: 1px solid var(--border-strong); border-radius: var(--radius-sm); background: var(--bg-panel-raised); color: var(--text); font: inherit; cursor: pointer; }
   48  .cfg-browser .cfg__edit { margin-bottom: var(--space-3); }
   49  .cfg__row--edited { background: color-mix(in srgb, var(--accent) 6%, transparent); }
   50  .cfg__row--edited td:first-child { box-shadow: inset 3px 0 var(--accent); }
   51  .cfg__row--rejected { outline: 1px solid var(--tone-error); outline-offset: -1px; }
   52  .cfg__preview { margin-top: var(--space-4); padding: var(--space-3); border: 1px dashed var(--border-strong); border-radius: var(--radius-md); }
   53  @media (max-width: 1200px) {
   54    .cfg__grid { grid-template-columns: minmax(0, 1fr); }
   55    .cfg__side { position: static; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); align-items: start; }
   56  }
   57  @media (max-width: 800px) {
   58    .cfg__side { display: flex; }
   59    .settings .cfg__table, .cfg__table tbody { display: block; }
   60    .cfg__table thead { display: none; }
   61    .cfg__table tr { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); border-bottom: 1px solid var(--border); padding: var(--space-3) 0; }
   62    .settings .cfg__table td { display: block; border: 0; padding: var(--space-2); }
   63    .cfg__table td:first-child, .cfg__table td:last-child { grid-column: 1 / -1; }
   64    .cfg__table td:nth-child(2)::before, .cfg__table td:nth-child(3)::before { content: attr(data-label); display: block; margin-bottom: var(--space-1); font-family: var(--font-ui); font-size: var(--fs-2xs); color: var(--text-muted); }
   65  }
   66  @media (prefers-reduced-motion: reduce) {
   67    .cfg__edit input, .cfg__edit select, .cfg__edit input[type="checkbox"]::before { transition: none; }
   68  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /* Settings cards use the shared palette for both themes. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | .cfg__grid { display: grid; grid-template-columns: minmax(260px, 300px) minmax(0, 1fr); gap: var(--space-6); align-items: start; } | Statement / continuation | Contributes .cfg__grid { display: grid; grid-template-columns: minmax(260px, 300px) minmax(0, 1fr); gap: var(--space-6); align-items: start; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | .cfg__side, .cfg__main { display: flex; flex-direction: column; gap: var(--space-5); min-width: 0; } | Statement / continuation | Contributes .cfg__side, .cfg__main { display: flex; flex-direction: column; gap: var(--space-5); min-width: 0; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | .cfg__side { position: sticky; top: var(--space-5); } | Statement / continuation | Contributes .cfg__side { position: sticky; top: var(--space-5); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | .settings .panel { overflow: hidden; } | Statement / continuation | Contributes .settings .panel { overflow: hidden; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | .settings .panel__header { padding: var(--space-5) var(--space-5) var(--space-3); border-bottom: 1px solid var(--border-subtle); } | Statement / continuation | Contributes .settings .panel__header { padding: var(--space-5) var(--space-5) var(--space-3); border-bottom: 1px solid var(--border-subtle); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | .settings .panel__body { padding: var(--space-5); } | Statement / continuation | Contributes .settings .panel__body { padding: var(--space-5); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | .cfg__intro { margin: 0 0 var(--space-3); font-size: var(--fs-sm); line-height: 1.65; overflow-wrap: anywhere; } | Statement / continuation | Contributes .cfg__intro { margin: 0 0 var(--space-3); font-size: var(--fs-sm); line-height: 1.65; overflow-wrap: anywhere; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | .cfg__section-intro, .cfg__save-state { display: flex; align-items: center; gap: var(--space-3); margin-bottom: var(--space-5); } | Statement / continuation | Contributes .cfg__section-intro, .cfg__save-state { display: flex; align-items: center; gap: var(--space-3); margin-bottom: var(--space-5); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | .cfg__section-intro .cfg__intro { margin: 0; } | Statement / continuation | Contributes .cfg__section-intro .cfg__intro { margin: 0; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | .cfg__section-icon { display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0; width: 40px; height: 40px; border-radius: var(--radius-md); color: var(--accent-strong); background: color-mix(in srgb, var(--accent) 10%, var(--bg-panel)); border: 1px solid color-mix(in srgb, var(--accent) 22%, var(--border)); } | Statement / continuation | Contributes .cfg__section-icon { display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0; width: 40px; height: 40px; border-radius: va… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | .cfg-protected .cfg__section-icon { color: var(--text-muted); background: var(--bg-inset); border-color: var(--border); } | Statement / continuation | Contributes .cfg-protected .cfg__section-icon { color: var(--text-muted); background: var(--bg-inset); border-color: var(--border); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | .cfg__section-count { font-size: var(--fs-xs); color: var(--text-muted); } | Statement / continuation | Contributes .cfg__section-count { font-size: var(--fs-xs); color: var(--text-muted); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | .cfg-changes { border-color: color-mix(in srgb, var(--accent) 30%, var(--border)); } | Statement / continuation | Contributes .cfg-changes { border-color: color-mix(in srgb, var(--accent) 30%, var(--border)); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | .cfg__save-state strong { display: block; font-size: var(--fs-md); color: var(--text-strong); } | Statement / continuation | Contributes .cfg__save-state strong { display: block; font-size: var(--fs-md); color: var(--text-strong); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | .cfg__save-state .muted { display: block; margin-top: var(--space-1); font-size: var(--fs-xs); } | Statement / continuation | Contributes .cfg__save-state .muted { display: block; margin-top: var(--space-1); font-size: var(--fs-xs); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | .cfg__save-state:not(.cfg__save-state--pending) .cfg__section-icon { color: var(--tone-ok); background: color-mix(in srgb, var(--tone-ok) 8%, var(--bg-panel)); border-color: color-mix(in srgb, var(--tone-ok) 22%, var(--border)); } | Statement / continuation | Contributes .cfg__save-state:not(.cfg__save-state--pending) .cfg__section-icon { color: var(--tone-ok); background: color-mix(in srgb, var(--tone-ok) 8%, var(--b… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | .cfg__actions { display: flex; flex-wrap: wrap; gap: var(--space-2); margin-bottom: var(--space-4); } | Statement / continuation | Contributes .cfg__actions { display: flex; flex-wrap: wrap; gap: var(--space-2); margin-bottom: var(--space-4); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | .settings .mbtn { min-height: 36px; padding: var(--space-2) var(--space-3); border-radius: var(--radius-md); } | Statement / continuation | Contributes .settings .mbtn { min-height: 36px; padding: var(--space-2) var(--space-3); border-radius: var(--radius-md); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | .cfg-changes .mbtn--accent { flex: 1; } | Statement / continuation | Contributes .cfg-changes .mbtn--accent { flex: 1; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | .cfg__result { margin: 0 0 var(--space-3); padding-left: var(--space-4); font-size: var(--fs-sm); overflow-wrap: anywhere; } | Statement / continuation | Contributes .cfg__result { margin: 0 0 var(--space-3); padding-left: var(--space-4); font-size: var(--fs-sm); overflow-wrap: anywhere; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | .cfg__table { table-layout: fixed; } | Statement / continuation | Contributes .cfg__table { table-layout: fixed; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | .cfg__table th:nth-child(1) { width: 27%; } | Statement / continuation | Contributes .cfg__table th:nth-child(1) { width: 27%; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | .cfg__table th:nth-child(2) { width: 23%; } | Statement / continuation | Contributes .cfg__table th:nth-child(2) { width: 23%; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | .cfg__table th:nth-child(3) { width: 15%; } | Statement / continuation | Contributes .cfg__table th:nth-child(3) { width: 15%; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | .cfg__table th:nth-child(4) { width: 35%; } | Statement / continuation | Contributes .cfg__table th:nth-child(4) { width: 35%; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | .settings .cfg__table th { padding: var(--space-3); text-align: left; background: var(--bg-inset); } | Statement / continuation | Contributes .settings .cfg__table th { padding: var(--space-3); text-align: left; background: var(--bg-inset); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | .settings .cfg__table td { padding: var(--space-4) var(--space-3); vertical-align: top; text-align: left; white-space: normal; overflow-wrap: anywhere; line-height: 1.6; } | Statement / continuation | Contributes .settings .cfg__table td { padding: var(--space-4) var(--space-3); vertical-align: top; text-align: left; white-space: normal; overflow-wrap: anywher… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | .cfg__table tr:last-child td { border-bottom: 0; } | Statement / continuation | Contributes .cfg__table tr:last-child td { border-bottom: 0; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | .cfg__table .badge { margin: 2px 0; max-width: 100%; } | Statement / continuation | Contributes .cfg__table .badge { margin: 2px 0; max-width: 100%; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | .cfg__label { display: block; color: var(--text-strong); font-weight: var(--fw-medium); } | Statement / continuation | Contributes .cfg__label { display: block; color: var(--text-strong); font-weight: var(--fw-medium); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | .cfg__key, .cfg__configured, .cfg__note { display: block; font-size: var(--fs-xs); overflow-wrap: anywhere; } | Statement / continuation | Contributes .cfg__key, .cfg__configured, .cfg__note { display: block; font-size: var(--fs-xs); overflow-wrap: anywhere; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | .cfg__key { margin-top: var(--space-1); } | Statement / continuation | Contributes .cfg__key { margin-top: var(--space-1); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | .cfg__configured { margin-top: var(--space-2); } | Statement / continuation | Contributes .cfg__configured { margin-top: var(--space-2); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | .cfg__note { line-height: 1.6; } | Statement / continuation | Contributes .cfg__note { line-height: 1.6; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | .cfg__note svg { vertical-align: -2px; margin-right: var(--space-1); } | Statement / continuation | Contributes .cfg__note svg { vertical-align: -2px; margin-right: var(--space-1); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | .cfg__edit { display: flex; flex-direction: column; gap: var(--space-2); font-size: var(--fs-sm); } | Statement / continuation | Contributes .cfg__edit { display: flex; flex-direction: column; gap: var(--space-2); font-size: var(--fs-sm); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | .cfg__edit input[type="text"], .cfg__edit input[type="number"], .cfg__edit select { width: 100%; min-width: 0; min-height: 38px; padding: var(--space-2) var(--space-3); background: var(--bg-inset); border: 1px solid var(--border-strong); border-radius: var(--radius-md); color: var(--text); font: inherit; transition: border-color var(--dur-fast) var(--ease); } | Statement / continuation | Contributes .cfg__edit input[type="text"], .cfg__edit input[type="number"], .cfg__edit select { width: 100%; min-width: 0; min-height: 38px; padding: var(--space… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | .cfg__edit input:hover, .cfg__edit select:hover { border-color: var(--accent); } | Statement / continuation | Contributes .cfg__edit input:hover, .cfg__edit select:hover { border-color: var(--accent); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | .cfg__edit input:focus-visible, .cfg__edit select:focus-visible { outline: var(--focus-ring-width) solid var(--focus-ring); outline-offset: 2px; } | Statement / continuation | Contributes .cfg__edit input:focus-visible, .cfg__edit select:focus-visible { outline: var(--focus-ring-width) solid var(--focus-ring); outline-offset: 2px; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | .cfg__edit input[type="checkbox"] { appearance: none; width: 36px; height: 20px; margin: var(--space-1) 0; padding: 2px; border-radius: var(--radius-pill); background: var(--border-strong); cursor: pointer; } | Statement / continuation | Contributes .cfg__edit input[type="checkbox"] { appearance: none; width: 36px; height: 20px; margin: var(--space-1) 0; padding: 2px; border-radius: var(--radius-… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | .cfg__edit input[type="checkbox"]::before { content: ""; display: block; width: 16px; height: 16px; border-radius: var(--radius-pill); background: var(--text-strong); transition: transform var(--dur-fast) var(--ease); } | Statement / continuation | Contributes .cfg__edit input[type="checkbox"]::before { content: ""; display: block; width: 16px; height: 16px; border-radius: var(--radius-pill); background: va… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | .cfg__edit input[type="checkbox"]:checked { background: var(--accent); } | Statement / continuation | Contributes .cfg__edit input[type="checkbox"]:checked { background: var(--accent); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | .cfg__edit input[type="checkbox"]:checked::before { transform: translateX(16px); background: var(--on-accent); } | Statement / continuation | Contributes .cfg__edit input[type="checkbox"]:checked::before { transform: translateX(16px); background: var(--on-accent); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | .cfg-persist &gt; .panel__body &gt; .cfg__edit { margin-top: var(--space-4); padding: var(--space-4); border: 1px dashed var(--border-strong); border-radius: var(--radius-md); background: var(--bg-inset); } | Statement / continuation | Contributes .cfg-persist &gt; .panel__body &gt; .cfg__edit { margin-top: var(--space-4); padding: var(--space-4); border: 1px dashed var(--border-strong); border-radiu… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | .cfg__edit input[type="file"] { width: 100%; min-width: 0; color: var(--text-muted); font-size: var(--fs-xs); } | Statement / continuation | Contributes .cfg__edit input[type="file"] { width: 100%; min-width: 0; color: var(--text-muted); font-size: var(--fs-xs); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | .cfg__edit input[type="file"]::file-selector-button { padding: var(--space-2) var(--space-3); margin-right: var(--space-2); border: 1px solid var(--border-strong); border-radius: var(--radius-sm); background: var(--bg-panel-raised); color: var(--text); font: inherit; cursor: pointer; } | Statement / continuation | Contributes .cfg__edit input[type="file"]::file-selector-button { padding: var(--space-2) var(--space-3); margin-right: var(--space-2); border: 1px solid var(--b… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | .cfg-browser .cfg__edit { margin-bottom: var(--space-3); } | Statement / continuation | Contributes .cfg-browser .cfg__edit { margin-bottom: var(--space-3); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | .cfg__row--edited { background: color-mix(in srgb, var(--accent) 6%, transparent); } | Statement / continuation | Contributes .cfg__row--edited { background: color-mix(in srgb, var(--accent) 6%, transparent); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | .cfg__row--edited td:first-child { box-shadow: inset 3px 0 var(--accent); } | Statement / continuation | Contributes .cfg__row--edited td:first-child { box-shadow: inset 3px 0 var(--accent); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | .cfg__row--rejected { outline: 1px solid var(--tone-error); outline-offset: -1px; } | Statement / continuation | Contributes .cfg__row--rejected { outline: 1px solid var(--tone-error); outline-offset: -1px; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | .cfg__preview { margin-top: var(--space-4); padding: var(--space-3); border: 1px dashed var(--border-strong); border-radius: var(--radius-md); } | Statement / continuation | Contributes .cfg__preview { margin-top: var(--space-4); padding: var(--space-3); border: 1px dashed var(--border-strong); border-radius: var(--radius-md); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | @media (max-width: 1200px) { | Statement / continuation | Contributes @media (max-width: 1200px) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | .cfg__grid { grid-template-columns: minmax(0, 1fr); } | Statement / continuation | Contributes .cfg__grid { grid-template-columns: minmax(0, 1fr); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | .cfg__side { position: static; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); align-items: start; } | Statement / continuation | Contributes .cfg__side { position: static; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); align-items: start; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | @media (max-width: 800px) { | Statement / continuation | Contributes @media (max-width: 800px) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | .cfg__side { display: flex; } | Statement / continuation | Contributes .cfg__side { display: flex; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | .settings .cfg__table, .cfg__table tbody { display: block; } | Statement / continuation | Contributes .settings .cfg__table, .cfg__table tbody { display: block; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | .cfg__table thead { display: none; } | Statement / continuation | Contributes .cfg__table thead { display: none; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | .cfg__table tr { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); border-bottom: 1px solid var(--border); padding: var(--space-3) 0; } | Statement / continuation | Contributes .cfg__table tr { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); border-bottom: 1px solid var(--border); padding: var(--space-3)… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | .settings .cfg__table td { display: block; border: 0; padding: var(--space-2); } | Statement / continuation | Contributes .settings .cfg__table td { display: block; border: 0; padding: var(--space-2); } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | .cfg__table td:first-child, .cfg__table td:last-child { grid-column: 1 / -1; } | Statement / continuation | Contributes .cfg__table td:first-child, .cfg__table td:last-child { grid-column: 1 / -1; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | .cfg__table td:nth-child(2)::before, .cfg__table td:nth-child(3)::before { content: attr(data-label); display: block; margin-bottom: var(--space-1); font-family: var(--font-ui); font-size: var(--fs-2xs); color: var(--text-muted); } | Statement / continuation | Contributes .cfg__table td:nth-child(2)::before, .cfg__table td:nth-child(3)::before { content: attr(data-label); display: block; margin-bottom: var(--space-1); … to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 | @media (prefers-reduced-motion: reduce) { | Statement / continuation | Contributes @media (prefers-reduced-motion: reduce) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | .cfg__edit input, .cfg__edit select, .cfg__edit input[type="checkbox"]::before { transition: none; } | Statement / continuation | Contributes .cfg__edit input, .cfg__edit select, .cfg__edit input[type="checkbox"]::before { transition: none; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-30135ea15c26b0"></a>

#### 10.635 Booster_T2/dashboard/frontend/src/styles/simulation.css

- Package and format — · css · simulation. 99 lines.
- Role simulation — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```css
    1  .simulation__views {
    2    display: grid;
    3    grid-template-columns: repeat(2, minmax(0, 1fr));
    4    gap: 1rem;
    5  }
    6  
    7  .simulation__view {
    8    min-width: 0;
    9    overflow: hidden;
   10    border: 1px solid var(--border);
   11    border-radius: 0.65rem;
   12    background: var(--bg-panel);
   13  }
   14  
   15  .simulation__view-header {
   16    display: flex;
   17    align-items: center;
   18    justify-content: space-between;
   19    gap: 0.6rem;
   20    padding: 0.85rem 1rem;
   21  }
   22  
   23  .simulation__view-header h2,
   24  .simulation__view-header p {
   25    margin: 0;
   26  }
   27  
   28  .simulation__view-header h2 {
   29    font-size: 1rem;
   30  }
   31  
   32  .simulation__view-header p,
   33  .simulation__status {
   34    font-size: 0.8rem;
   35    color: var(--text-muted);
   36  }
   37  
   38  .simulation__view img,
   39  .simulation__empty {
   40    display: block;
   41    width: 100%;
   42    aspect-ratio: 4 / 3;
   43    object-fit: contain;
   44    background: var(--bg-inset);
   45  }
   46  
   47  .simulation__empty {
   48    display: grid;
   49    place-items: center;
   50    color: var(--text-muted);
   51    font-size: 0.85rem;
   52  }
   53  
   54  .simulation__launch {
   55    margin-top: 1rem;
   56  }
   57  
   58  .simulation__launch code {
   59    overflow-wrap: anywhere;
   60  }
   61  
   62  @media (max-width: 1000px) {
   63    .simulation__views {
   64      grid-template-columns: 1fr;
   65    }
   66  }
   67  
   68  .simulation__task {
   69    display: grid;
   70    gap: 0.5rem;
   71    margin-bottom: 1rem;
   72    padding: 1rem;
   73    border: 1px solid var(--border);
   74    border-radius: 0.65rem;
   75    background: var(--bg-panel);
   76  }
   77  
   78  .simulation__task div {
   79    display: flex;
   80    gap: 0.5rem;
   81  }
   82  
   83  .simulation__task input {
   84    flex: 1;
   85    min-width: 0;
   86    padding: 0.55rem;
   87    color: var(--text);
   88    background: var(--bg-inset);
   89    border: 1px solid var(--border);
   90    border-radius: 0.4rem;
   91  }
   92  
   93  .simulation__task p {
   94    margin: 0;
   95  }
   96  
   97  .simulation__task code {
   98    overflow-wrap: anywhere;
   99  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | .simulation__views { | Statement / continuation | Contributes .simulation__views { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | grid-template-columns: repeat(2, minmax(0, 1fr)); | Statement / continuation | Contributes grid-template-columns: repeat(2, minmax(0, 1fr)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | gap: 1rem; | Statement / continuation | Contributes gap: 1rem; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | .simulation__view { | Statement / continuation | Contributes .simulation__view { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | min-width: 0; | Statement / continuation | Contributes min-width: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | overflow: hidden; | Statement / continuation | Contributes overflow: hidden; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | border: 1px solid var(--border); | Statement / continuation | Contributes border: 1px solid var(--border); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | border-radius: 0.65rem; | Statement / continuation | Contributes border-radius: 0.65rem; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | background: var(--bg-panel); | Statement / continuation | Contributes background: var(--bg-panel); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | .simulation__view-header { | Statement / continuation | Contributes .simulation__view-header { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | justify-content: space-between; | Statement / continuation | Contributes justify-content: space-between; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | gap: 0.6rem; | Statement / continuation | Contributes gap: 0.6rem; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | padding: 0.85rem 1rem; | Statement / continuation | Contributes padding: 0.85rem 1rem; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | .simulation__view-header h2, | Statement / continuation | Contributes .simulation__view-header h2, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | .simulation__view-header p { | Statement / continuation | Contributes .simulation__view-header p { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | .simulation__view-header h2 { | Statement / continuation | Contributes .simulation__view-header h2 { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | font-size: 1rem; | Statement / continuation | Contributes font-size: 1rem; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | .simulation__view-header p, | Statement / continuation | Contributes .simulation__view-header p, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | .simulation__status { | Statement / continuation | Contributes .simulation__status { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | font-size: 0.8rem; | Statement / continuation | Contributes font-size: 0.8rem; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | .simulation__view img, | Statement / continuation | Contributes .simulation__view img, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | .simulation__empty { | Statement / continuation | Contributes .simulation__empty { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | display: block; | Statement / continuation | Contributes display: block; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | width: 100%; | Statement / continuation | Contributes width: 100%; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | aspect-ratio: 4 / 3; | Statement / continuation | Contributes aspect-ratio: 4 / 3; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | object-fit: contain; | Statement / continuation | Contributes object-fit: contain; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | background: var(--bg-inset); | Statement / continuation | Contributes background: var(--bg-inset); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | .simulation__empty { | Statement / continuation | Contributes .simulation__empty { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | place-items: center; | Statement / continuation | Contributes place-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | font-size: 0.85rem; | Statement / continuation | Contributes font-size: 0.85rem; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | .simulation__launch { | Statement / continuation | Contributes .simulation__launch { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | margin-top: 1rem; | Statement / continuation | Contributes margin-top: 1rem; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | .simulation__launch code { | Statement / continuation | Contributes .simulation__launch code { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | overflow-wrap: anywhere; | Statement / continuation | Contributes overflow-wrap: anywhere; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | @media (max-width: 1000px) { | Statement / continuation | Contributes @media (max-width: 1000px) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | .simulation__views { | Statement / continuation | Contributes .simulation__views { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | grid-template-columns: 1fr; | Statement / continuation | Contributes grid-template-columns: 1fr; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | .simulation__task { | Statement / continuation | Contributes .simulation__task { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | gap: 0.5rem; | Statement / continuation | Contributes gap: 0.5rem; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | margin-bottom: 1rem; | Statement / continuation | Contributes margin-bottom: 1rem; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | padding: 1rem; | Statement / continuation | Contributes padding: 1rem; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | border: 1px solid var(--border); | Statement / continuation | Contributes border: 1px solid var(--border); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | border-radius: 0.65rem; | Statement / continuation | Contributes border-radius: 0.65rem; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | background: var(--bg-panel); | Statement / continuation | Contributes background: var(--bg-panel); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | .simulation__task div { | Statement / continuation | Contributes .simulation__task div { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | gap: 0.5rem; | Statement / continuation | Contributes gap: 0.5rem; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | .simulation__task input { | Statement / continuation | Contributes .simulation__task input { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | flex: 1; | Statement / continuation | Contributes flex: 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | min-width: 0; | Statement / continuation | Contributes min-width: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | padding: 0.55rem; | Statement / continuation | Contributes padding: 0.55rem; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | color: var(--text); | Statement / continuation | Contributes color: var(--text); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | background: var(--bg-inset); | Statement / continuation | Contributes background: var(--bg-inset); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | border: 1px solid var(--border); | Statement / continuation | Contributes border: 1px solid var(--border); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | border-radius: 0.4rem; | Statement / continuation | Contributes border-radius: 0.4rem; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | .simulation__task p { | Statement / continuation | Contributes .simulation__task p { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | .simulation__task code { | Statement / continuation | Contributes .simulation__task code { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | overflow-wrap: anywhere; | Statement / continuation | Contributes overflow-wrap: anywhere; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-e15be7f87618b0"></a>

#### 10.636 Booster_T2/dashboard/frontend/src/styles/teleop.css

- Package and format — · css · browser / Node.js build. 880 lines.
- Role teleop — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```css
    1  /*
    2   * Teleop page (Stage 13; console layout 2026-10-07):
    3   *   main camera          | keyboard controls | current command
    4   *                        |                   | command presets
    5   *   camera thumbnails    | robot status      | teleop path status
    6   *   velocity presets     | speed limits      | help
    7   * A robot without a teleop path gets the unavailable panel instead of the grid.
    8   */
    9  
   10  /* Keyboard status line (bottom of the keyboard panel; unavailable panel). */
   11  .kbcard {
   12    display: flex;
   13    align-items: center;
   14    gap: var(--space-3);
   15    padding: 8px var(--space-3);
   16    background: color-mix(in srgb, var(--tone) 9%, var(--bg-inset));
   17    border: 1px solid color-mix(in srgb, var(--tone) 40%, var(--border));
   18    border-radius: var(--radius-md);
   19  }
   20  .kbcard svg {
   21    flex-shrink: 0;
   22    color: var(--tone);
   23  }
   24  .kbcard div {
   25    display: flex;
   26    flex-direction: column;
   27    min-width: 0;
   28  }
   29  .kbcard strong {
   30    color: var(--text-strong);
   31    font-size: var(--fs-sm);
   32  }
   33  .kbcard span {
   34    color: var(--text-muted);
   35    font-size: var(--fs-xs);
   36  }
   37  
   38  .teleop__unavailable .panel__body {
   39    display: flex;
   40    flex-direction: column;
   41    gap: var(--space-3);
   42  }
   43  
   44  /* ---- Grid ---- */
   45  .teleop__grid {
   46    display: grid;
   47    grid-template-columns: repeat(12, minmax(0, 1fr));
   48    grid-template-rows: minmax(0, 1fr) auto auto auto;
   49    grid-template-areas:
   50      "cam    cam    cam    cam    cam    cam    kb     kb     kb     cmd    cmd    cmd"
   51      "cam    cam    cam    cam    cam    cam    kb     kb     kb     cpre   cpre   cpre"
   52      "thumbs thumbs thumbs thumbs thumbs thumbs robot  robot  robot  status status status"
   53      "vpre   vpre   vpre   vpre   limits limits limits help   help   help   help   help";
   54    gap: var(--space-3);
   55  }
   56  .ta-cam { grid-area: cam; }
   57  .ta-kb { grid-area: kb; }
   58  .ta-cmd { grid-area: cmd; }
   59  .ta-cpresets { grid-area: cpre; }
   60  .ta-thumbs { grid-area: thumbs; }
   61  .ta-robot { grid-area: robot; }
   62  .ta-status { grid-area: status; }
   63  .ta-presets { grid-area: vpre; }
   64  .ta-limits { grid-area: limits; }
   65  .ta-help { grid-area: help; }
   66  
   67  .teleop__grid .panel {
   68    display: flex;
   69    flex-direction: column;
   70    min-width: 0;
   71  }
   72  .teleop__grid .panel__header {
   73    min-height: 44px;
   74    padding: 10px 14px 6px;
   75  }
   76  .teleop__grid .panel__title {
   77    font-size: 14.5px;
   78  }
   79  .teleop__grid .panel__body {
   80    flex: 1;
   81    display: flex;
   82    flex-direction: column;
   83    padding: 6px 14px 12px;
   84  }
   85  
   86  /* ---- Main camera ---- */
   87  .cam__head {
   88    display: inline-flex;
   89    align-items: center;
   90    flex-wrap: wrap;
   91    justify-content: flex-end;
   92    gap: 6px;
   93  }
   94  .cam__pick {
   95    position: relative;
   96    display: inline-flex;
   97    align-items: center;
   98    color: var(--text-muted);
   99  }
  100  .cam__pick svg {
  101    position: absolute;
  102    right: 6px;
  103    pointer-events: none;
  104  }
  105  .cam__select {
  106    appearance: none;
  107    max-width: 220px;
  108    padding: 4px 26px 4px 10px;
  109    border: 1px solid var(--border-strong);
  110    border-radius: var(--radius-sm);
  111    background: var(--bg-inset);
  112    color: var(--text-strong);
  113    font: 600 var(--fs-xs) var(--font-ui);
  114    cursor: pointer;
  115  }
  116  .cam__select:hover {
  117    border-color: var(--accent);
  118  }
  119  .cam__chip {
  120    padding: 3px 8px;
  121    border: 1px solid var(--border-strong);
  122    border-radius: var(--radius-sm);
  123    background: var(--bg-inset);
  124    color: var(--text);
  125    font-size: var(--fs-2xs);
  126    white-space: nowrap;
  127  }
  128  .cam__tools {
  129    display: inline-flex;
  130    gap: 2px;
  131    margin-left: 4px;
  132  }
  133  .cam__tool {
  134    display: grid;
  135    place-items: center;
  136    width: 30px;
  137    height: 28px;
  138    border: 1px solid transparent;
  139    border-radius: var(--radius-sm);
  140    background: transparent;
  141    color: var(--text-muted);
  142    cursor: pointer;
  143    transition: background var(--dur-fast) var(--ease), color var(--dur-fast) var(--ease);
  144  }
  145  .cam__tool:hover:not(:disabled) {
  146    background: var(--bg-hover);
  147    color: var(--text-strong);
  148  }
  149  .cam__tool--on {
  150    border-color: color-mix(in srgb, var(--accent) 60%, transparent);
  151    color: var(--accent-strong);
  152  }
  153  .cam__tool:disabled {
  154    opacity: var(--opacity-disabled);
  155    cursor: not-allowed;
  156  }
  157  .cam .panel__body {
  158    padding-top: 2px;
  159  }
  160  /* The frame is at least 16:9 at the full panel width and grows with the row. */
  161  .cam__frame {
  162    position: relative;
  163    flex: 1;
  164    width: 100%;
  165    min-height: 0;
  166    aspect-ratio: 16 / 9;
  167    border-radius: var(--radius-md);
  168    overflow: hidden;
  169    /* Viewfinder: four corner brackets, a fine grid, a soft vignette. Static on purpose:
  170     * nothing moves while there is no stream, so an empty frame never looks live. */
  171    --cam-mark: color-mix(in srgb, var(--robot-accent) 55%, transparent);
  172    --cam-grid: color-mix(in srgb, var(--border) 40%, transparent);
  173    background:
  174      linear-gradient(var(--cam-mark), var(--cam-mark)) left 14px top 14px / 26px 2px no-repeat,
  175      linear-gradient(var(--cam-mark), var(--cam-mark)) left 14px top 14px / 2px 26px no-repeat,
  176      linear-gradient(var(--cam-mark), var(--cam-mark)) right 14px top 14px / 26px 2px no-repeat,
  177      linear-gradient(var(--cam-mark), var(--cam-mark)) right 14px top 14px / 2px 26px no-repeat,
  178      linear-gradient(var(--cam-mark), var(--cam-mark)) left 14px bottom 14px / 26px 2px no-repeat,
  179      linear-gradient(var(--cam-mark), var(--cam-mark)) left 14px bottom 14px / 2px 26px no-repeat,
  180      linear-gradient(var(--cam-mark), var(--cam-mark)) right 14px bottom 14px / 26px 2px no-repeat,
  181      linear-gradient(var(--cam-mark), var(--cam-mark)) right 14px bottom 14px / 2px 26px no-repeat,
  182      radial-gradient(ellipse at center, transparent 45%, color-mix(in srgb, var(--bg-app) 70%, transparent) 100%),
  183      repeating-linear-gradient(0deg, var(--cam-grid) 0 1px, transparent 1px 48px),
  184      repeating-linear-gradient(90deg, var(--cam-grid) 0 1px, transparent 1px 48px),
  185      var(--bg-inset);
  186    border: 1px solid var(--border);
  187    box-shadow: inset 0 0 40px color-mix(in srgb, var(--bg-app) 60%, transparent);
  188  }
  189  /* Framing grid (rule of thirds) over the image. */
  190  .cam__frame--grid::after {
  191    content: "";
  192    position: absolute;
  193    inset: 0;
  194    pointer-events: none;
  195    background:
  196      linear-gradient(90deg, transparent calc(33.33% - 0.5px), var(--framing-line) calc(33.33% - 0.5px) calc(33.33% + 0.5px), transparent calc(33.33% + 0.5px) calc(66.66% - 0.5px), var(--framing-line) calc(66.66% - 0.5px) calc(66.66% + 0.5px), transparent calc(66.66% + 0.5px)),
  197      linear-gradient(180deg, transparent calc(33.33% - 0.5px), var(--framing-line) calc(33.33% - 0.5px) calc(33.33% + 0.5px), transparent calc(33.33% + 0.5px) calc(66.66% - 0.5px), var(--framing-line) calc(66.66% - 0.5px) calc(66.66% + 0.5px), transparent calc(66.66% + 0.5px));
  198  }
  199  .cam__frame:fullscreen {
  200    border-radius: 0;
  201    aspect-ratio: auto;
  202  }
  203  /* The robot's image fills the frame (4:3 cameras are stretched on purpose). */
  204  .cam__image {
  205    position: absolute;
  206    inset: 0;
  207    width: 100%;
  208    height: 100%;
  209    display: block;
  210    object-fit: fill;
  211  }
  212  .cam__frame canvas.cam__image,
  213  .cam-thumb__frame canvas.cam__image {
  214    width: 100% !important;
  215    height: 100% !important;
  216  }
  217  .cam__image--stale {
  218    opacity: 0.55;
  219    filter: grayscale(0.6);
  220  }
  221  .cam__empty {
  222    position: absolute;
  223    inset: 0;
  224    display: flex;
  225    flex-direction: column;
  226    align-items: center;
  227    justify-content: center;
  228    gap: 8px;
  229    padding: var(--space-4);
  230    color: var(--text-muted);
  231    font-size: var(--fs-sm);
  232    text-align: center;
  233  }
  234  .cam__empty svg {
  235    box-sizing: content-box;
  236    padding: 14px;
  237    border-radius: 50%;
  238    color: var(--text-faint);
  239    background: color-mix(in srgb, var(--bg-panel) 80%, transparent);
  240    border: 1px solid var(--border);
  241  }
  242  .cam__hint {
  243    color: var(--text-faint);
  244    font-size: var(--fs-xs);
  245  }
  246  
  247  /* ---- Camera thumbnails ---- */
  248  .cam-thumbs__row {
  249    display: grid;
  250    grid-template-columns: repeat(4, minmax(0, 1fr));
  251    gap: var(--space-2);
  252  }
  253  .cam-thumb {
  254    display: flex;
  255    flex-direction: column;
  256    gap: 6px;
  257    padding: 7px;
  258    border: 1px solid var(--border-strong);
  259    border-radius: var(--radius-md);
  260    background: var(--bg-inset);
  261    color: var(--text);
  262    font: inherit;
  263    text-align: left;
  264    cursor: pointer;
  265    transition: border-color var(--dur-fast) var(--ease), box-shadow var(--dur-fast) var(--ease);
  266  }
  267  .cam-thumb:hover {
  268    border-color: color-mix(in srgb, var(--accent) 60%, var(--border-strong));
  269  }
  270  .cam-thumb--active {
  271    border-color: var(--accent-strong);
  272    box-shadow: 0 0 0 1px var(--accent-strong), 0 0 16px var(--accent-glow);
  273  }
  274  .cam-thumb--empty {
  275    cursor: default;
  276  }
  277  .cam-thumb--empty:hover {
  278    border-color: var(--border-strong);
  279  }
  280  .cam-thumb__label {
  281    overflow: hidden;
  282    color: var(--text-strong);
  283    font-size: var(--fs-xs);
  284    font-weight: 600;
  285    white-space: nowrap;
  286    text-overflow: ellipsis;
  287  }
  288  .cam-thumb__frame {
  289    position: relative;
  290    display: grid;
  291    place-items: center;
  292    aspect-ratio: 16 / 9;
  293    overflow: hidden;
  294    border-radius: var(--radius-sm);
  295    background: color-mix(in srgb, var(--bg-app) 70%, var(--bg-inset));
  296    color: var(--text-faint);
  297  }
  298  .cam-thumb__state {
  299    position: absolute;
  300    left: 5px;
  301    top: 5px;
  302    padding: 1px 6px;
  303    border-radius: 4px;
  304    background: var(--pill);
  305    color: var(--pill-text);
  306    font: 700 9.5px/1.5 var(--font-mono);
  307    letter-spacing: 0.06em;
  308  }
  309  
  310  /* ---- Keyboard controls ---- */
  311  .kb__body {
  312    gap: var(--space-3);
  313  }
  314  .kb__main {
  315    flex: 1;
  316    display: grid;
  317    grid-template-columns: minmax(0, 1fr) auto;
  318    align-items: center;
  319    gap: var(--space-3);
  320  }
  321  .kb__pad {
  322    display: grid;
  323    grid-template-columns: repeat(3, minmax(0, 76px));
  324    grid-template-areas:
  325      "q     w     e"
  326      "a     s     d"
  327      "space space space";
  328    justify-content: center;
  329    gap: 12px 10px;
  330  }
  331  .kb__q { grid-area: q; }
  332  .kb__w { grid-area: w; }
  333  .kb__e { grid-area: e; }
  334  .kb__a { grid-area: a; }
  335  .kb__s { grid-area: s; }
  336  .kb__d { grid-area: d; }
  337  .kb__space { grid-area: space; margin-top: 6px; }
  338  .kb__cell {
  339    display: flex;
  340    justify-content: center;
  341  }
  342  .keycap {
  343    display: flex;
  344    flex-direction: column;
  345    align-items: center;
  346    gap: 4px;
  347    text-align: center;
  348  }
  349  .keycap__key {
  350    display: inline-grid;
  351    place-items: center;
  352    min-width: 62px;
  353    height: 58px;
  354    padding: 0 10px;
  355    border: 1.5px solid var(--accent-strong);
  356    border-radius: var(--radius-md);
  357    background:
  358      linear-gradient(180deg, var(--panel-sheen), transparent 55%),
  359      linear-gradient(180deg, color-mix(in srgb, var(--accent) 26%, var(--bg-inset)), color-mix(in srgb, var(--accent) 8%, var(--bg-inset)));
  360    color: var(--text-strong);
  361    font: 700 22px var(--font-ui);
  362    box-shadow:
  363      inset 0 1px 0 color-mix(in srgb, var(--text-strong) 14%, transparent),
  364      0 0 14px color-mix(in srgb, var(--accent) 28%, transparent);
  365    transition: transform 60ms ease, background 60ms ease, box-shadow 60ms ease;
  366  }
  367  .keycap__caption {
  368    font-size: var(--fs-xs);
  369    color: var(--text);
  370    white-space: nowrap;
  371  }
  372  .keycap__sub {
  373    font-size: var(--fs-2xs);
  374    color: var(--tone-warn);
  375  }
  376  .keycap--active .keycap__key {
  377    background: var(--accent);
  378    color: var(--on-accent);
  379    transform: translateY(2px);
  380    box-shadow: 0 0 22px var(--accent-glow);
  381  }
  382  .keycap--disabled {
  383    opacity: 0.4;
  384  }
  385  .keycap--disabled .keycap__key {
  386    box-shadow: none;
  387  }
  388  /* Space: one red block, label and caption inside. */
  389  .keycap--stop {
  390    width: 100%;
  391    gap: 2px;
  392    padding: 16px 8px;
  393    border: 1px solid color-mix(in srgb, var(--tone-error) 80%, white 10%);
  394    border-radius: var(--radius-md);
  395    background: linear-gradient(180deg, color-mix(in srgb, var(--pill-error) 85%, white 6%), color-mix(in srgb, var(--pill-error) 70%, black 10%));
  396    box-shadow: 0 0 22px color-mix(in srgb, var(--tone-error) 35%, transparent), inset 0 1px 0 color-mix(in srgb, var(--pill-text-light) 18%, transparent);
  397  }
  398  .keycap--stop .keycap__key {
  399    min-width: 0;
  400    height: auto;
  401    border: 0;
  402    background: transparent;
  403    box-shadow: none;
  404    color: var(--pill-text-light);
  405    font-size: 22px;
  406  }
  407  .keycap--stop .keycap__caption {
  408    color: var(--pill-text-light);
  409    font-size: var(--fs-sm);
  410    font-weight: 600;
  411  }
  412  .keycap--stop .keycap__sub {
  413    color: color-mix(in srgb, var(--pill-text-light) 75%, transparent);
  414  }
  415  .keycap--stop.keycap--active {
  416    box-shadow: 0 0 0 2px var(--pill-text-light), 0 0 26px color-mix(in srgb, var(--tone-error) 60%, transparent);
  417  }
  418  /* Modifier keys: label and caption inside one key box. */
  419  .kb__mods {
  420    display: flex;
  421    flex-direction: column;
  422    gap: 8px;
  423    margin: 0;
  424    padding: 0;
  425    list-style: none;
  426  }
  427  .keycap--small {
  428    width: 68px;
  429    gap: 1px;
  430    padding: 6px 4px;
  431    border: 1.5px solid color-mix(in srgb, var(--accent-strong) 75%, transparent);
  432    border-radius: var(--radius-md);
  433    background: linear-gradient(180deg, color-mix(in srgb, var(--accent) 16%, var(--bg-inset)), var(--bg-inset));
  434    box-shadow: 0 0 10px color-mix(in srgb, var(--accent) 18%, transparent);
  435  }
  436  .keycap--small .keycap__key {
  437    min-width: 0;
  438    height: auto;
  439    padding: 0;
  440    border: 0;
  441    background: transparent;
  442    box-shadow: none;
  443    font-size: 16px;
  444  }
  445  .keycap--small .keycap__caption {
  446    color: var(--text-muted);
  447    font-size: var(--fs-2xs);
  448  }
  449  .keycap--small.keycap--active {
  450    background: var(--accent);
  451    box-shadow: 0 0 18px var(--accent-glow);
  452  }
  453  .keycap--small.keycap--active .keycap__key {
  454    transform: none;
  455    background: transparent;
  456  }
  457  .keycap--small.keycap--active .keycap__caption {
  458    color: var(--on-accent);
  459  }
  460  
  461  /* ---- Current command ---- */
  462  .cmd .panel__body {
  463    gap: 4px;
  464  }
  465  .cmd__name {
  466    margin: 0 0 2px;
  467    color: var(--text-muted);
  468    font-size: var(--fs-sm);
  469  }
  470  .cmd__name strong {
  471    color: var(--text-strong);
  472  }
  473  .cmd-axis {
  474    display: grid;
  475    grid-template-columns: 112px minmax(0, 1fr);
  476    align-items: end;
  477    gap: var(--space-4);
  478    padding: 6px 0;
  479  }
  480  .cmd-axis__value {
  481    display: flex;
  482    flex-direction: column;
  483    gap: 4px;
  484  }
  485  .cmd-axis__label {
  486    font-size: var(--fs-xs);
  487    color: var(--text-muted);
  488    white-space: nowrap;
  489  }
  490  .cmd-axis__number {
  491    padding: 4px 10px;
  492    border: 1px solid var(--border-strong);
  493    border-radius: var(--radius-sm);
  494    background: var(--bg-inset);
  495    color: var(--text-strong);
  496    font-size: 22px;
  497    font-weight: 700;
  498    line-height: 1.25;
  499    letter-spacing: -0.02em;
  500  }
  501  .cmd-axis__number small {
  502    display: none;
  503  }
  504  .cmd-axis__scale {
  505    padding-bottom: 2px;
  506  }
  507  .cmd-axis .metric__track::before {
  508    height: 4px;
  509    margin-top: -2px;
  510    border-radius: var(--radius-pill);
  511    background: color-mix(in srgb, var(--border-strong) 80%, transparent);
  512  }
  513  .cmd-axis .metric__tick {
  514    display: none;
  515  }
  516  .cmd-axis__fill {
  517    position: absolute;
  518    top: 50%;
  519    height: 4px;
  520    margin-top: -2px;
  521    border-radius: var(--radius-pill);
  522    background: color-mix(in srgb, var(--metric-color) 70%, transparent);
  523    transition: left 0.15s linear, width 0.15s linear;
  524  }
  525  .cmd-axis .metric__marker {
  526    width: 10px;
  527    height: 20px;
  528    margin-left: -5px;
  529    border-radius: 3px;
  530    background: var(--metric-color);
  531    box-shadow: 0 0 0 2px var(--bg-panel), 0 0 12px var(--metric-color);
  532    transition: left 0.15s linear;
  533  }
  534  .cmd-axis__ends {
  535    display: flex;
  536    justify-content: space-between;
  537    margin-top: 6px;
  538    font-size: var(--fs-2xs);
  539    color: var(--text-muted);
  540  }
  541  .cmd__reported {
  542    display: flex;
  543    flex-wrap: wrap;
  544    align-items: center;
  545    gap: 4px var(--space-2);
  546    margin-top: 4px;
  547    padding-top: 8px;
  548    border-top: 1px solid var(--border);
  549    font-size: var(--fs-xs);
  550  }
  551  .cmd__subhead {
  552    color: var(--text-muted);
  553    font-size: var(--fs-2xs);
  554    font-weight: var(--fw-medium);
  555    letter-spacing: 0.06em;
  556    text-transform: uppercase;
  557  }
  558  .cmd__values {
  559    flex: 1;
  560    color: var(--text-strong);
  561  }
  562  .cmd__values--stale {
  563    color: var(--tone-stale);
  564    text-decoration: line-through dotted;
  565  }
  566  .cmd__empty {
  567    flex: 1;
  568  }
  569  .cmd__foot {
  570    margin: 2px 0 0;
  571    color: var(--text-muted);
  572    font-size: var(--fs-2xs);
  573  }
  574  .cmd__clamped {
  575    color: var(--tone-warn);
  576  }
  577  
  578  /* ---- Command presets ---- */
  579  .cpresets__grid {
  580    display: grid;
  581    grid-template-columns: repeat(3, minmax(0, 1fr));
  582    gap: var(--space-2);
  583  }
  584  .cpreset {
  585    display: inline-flex;
  586    align-items: center;
  587    justify-content: center;
  588    gap: 7px;
  589    min-height: 38px;
  590    padding: 0 8px;
  591    border: 1px solid var(--border-strong);
  592    border-radius: var(--radius-sm);
  593    background: var(--bg-inset);
  594    color: var(--text-strong);
  595    font: 500 var(--fs-sm) var(--font-ui);
  596    white-space: nowrap;
  597    user-select: none;
  598    touch-action: none;
  599  }
  600  .cpreset svg {
  601    flex-shrink: 0;
  602    color: var(--text-muted);
  603  }
  604  button.cpreset {
  605    cursor: pointer;
  606    transition: background var(--dur-fast) var(--ease), border-color var(--dur-fast) var(--ease);
  607  }
  608  button.cpreset:hover:not(:disabled) {
  609    background: var(--bg-hover);
  610    border-color: color-mix(in srgb, var(--accent) 50%, var(--border-strong));
  611  }
  612  button.cpreset:disabled {
  613    opacity: var(--opacity-disabled);
  614    cursor: not-allowed;
  615  }
  616  .cpreset--factor {
  617    cursor: default;
  618  }
  619  .cpreset--on {
  620    border-color: var(--accent-strong);
  621    background: linear-gradient(180deg, color-mix(in srgb, var(--accent) 34%, transparent), color-mix(in srgb, var(--accent) 14%, transparent)), var(--bg-inset);
  622    box-shadow: 0 0 14px color-mix(in srgb, var(--accent) 30%, transparent);
  623  }
  624  .cpreset--on svg {
  625    color: var(--text-strong);
  626  }
  627  .cpreset--stop svg {
  628    color: var(--tone-error);
  629    fill: var(--tone-error);
  630  }
  631  .cpreset--stop.cpreset--on {
  632    border-color: var(--tone-error);
  633    background: color-mix(in srgb, var(--tone-error) 22%, var(--bg-inset));
  634    box-shadow: 0 0 14px color-mix(in srgb, var(--tone-error) 30%, transparent);
  635  }
  636  
  637  /* ---- Robot status ---- */
  638  .rstat__row {
  639    display: flex;
  640    align-items: center;
  641    justify-content: space-between;
  642    gap: var(--space-3);
  643    min-height: 30px;
  644    border-bottom: 1px solid var(--border-subtle);
  645    font-size: var(--fs-sm);
  646  }
  647  .rstat__row:last-child {
  648    border-bottom: 0;
  649  }
  650  .rstat__label {
  651    display: inline-flex;
  652    align-items: center;
  653    gap: 9px;
  654    color: var(--text);
  655    white-space: nowrap;
  656  }
  657  .rstat__label svg {
  658    color: var(--tone-ok);
  659  }
  660  .rstat__value {
  661    display: inline-flex;
  662    align-items: center;
  663    gap: var(--space-2);
  664    min-width: 0;
  665    color: var(--text-strong);
  666    text-align: right;
  667  }
  668  .rstat__badges {
  669    display: inline-flex;
  670    flex-wrap: wrap;
  671    justify-content: flex-end;
  672    gap: 4px;
  673  }
  674  .rstat__badges .source-badge {
  675    padding: 1px 7px;
  676    font-size: 9.5px;
  677    box-shadow: none;
  678  }
  679  .rstat__bar {
  680    position: relative;
  681    width: 110px;
  682    height: 7px;
  683    overflow: hidden;
  684    border-radius: var(--radius-pill);
  685    background: var(--bg-inset);
  686    border: 1px solid var(--border);
  687  }
  688  .rstat__bar span {
  689    position: absolute;
  690    inset: 0 auto 0 0;
  691    border-radius: inherit;
  692    background: linear-gradient(90deg, color-mix(in srgb, var(--tone-ok) 70%, transparent), var(--tone-ok));
  693  }
  694  .rstat__link {
  695    color: var(--tone);
  696    font-weight: 600;
  697  }
  698  
  699  /* ---- Teleop path status ---- */
  700  .tstat .flag {
  701    min-height: 30px;
  702  }
  703  .tstat .flag__label {
  704    font-size: var(--fs-sm);
  705  }
  706  .tstat .sdot {
  707    font-size: var(--fs-sm);
  708  }
  709  .tstat__foot {
  710    display: flex;
  711    flex-wrap: wrap;
  712    gap: 2px var(--space-3);
  713    margin: auto 0 0;
  714    padding-top: 6px;
  715    color: var(--text-muted);
  716    font-size: var(--fs-2xs);
  717  }
  718  .tstat__fresh {
  719    color: var(--tone-ok);
  720  }
  721  .tstat__stale {
  722    color: var(--tone-stale);
  723  }
  724  .tstat__reason {
  725    color: var(--text-strong);
  726  }
  727  
  728  /* ---- Velocity presets ---- */
  729  .presets__grid {
  730    flex: 1;
  731    display: grid;
  732    grid-template-columns: repeat(4, minmax(0, 1fr));
  733    gap: var(--space-2);
  734  }
  735  .preset {
  736    display: flex;
  737    flex-direction: column;
  738    align-items: center;
  739    justify-content: center;
  740    gap: 5px;
  741    padding: 8px 4px;
  742    border: 1px solid var(--border-strong);
  743    border-radius: var(--radius-md);
  744    background: var(--bg-inset);
  745    color: var(--text);
  746    font: inherit;
  747    cursor: pointer;
  748    transition: background var(--dur-fast) var(--ease), border-color var(--dur-fast) var(--ease), box-shadow var(--dur-fast) var(--ease);
  749  }
  750  .preset__name {
  751    color: var(--text-strong);
  752    font-size: var(--fs-sm);
  753  }
  754  .preset svg {
  755    color: var(--text);
  756  }
  757  .preset__speed {
  758    font-size: var(--fs-xs);
  759    color: var(--text-strong);
  760  }
  761  .preset small {
  762    color: var(--text-faint);
  763    font-size: var(--fs-2xs);
  764  }
  765  .preset:hover:not(:disabled) {
  766    background: var(--bg-hover);
  767    border-color: color-mix(in srgb, var(--accent) 50%, var(--border-strong));
  768  }
  769  .preset--active {
  770    border-color: var(--accent-strong);
  771    background: linear-gradient(180deg, color-mix(in srgb, var(--accent) 34%, transparent), color-mix(in srgb, var(--accent) 12%, transparent)), var(--bg-inset);
  772    box-shadow: 0 0 0 1px var(--accent-strong), 0 0 18px color-mix(in srgb, var(--accent) 32%, transparent);
  773  }
  774  .preset--active svg {
  775    color: var(--text-strong);
  776  }
  777  .preset:disabled {
  778    cursor: not-allowed;
  779  }
  780  .preset:disabled .preset__speed {
  781    color: var(--text-muted);
  782  }
  783  
  784  /* ---- Speed limits + help ---- */
  785  .limits__list,
  786  .help__list {
  787    margin: 0;
  788  }
  789  .limits__list div {
  790    display: grid;
  791    grid-template-columns: 1fr auto;
  792    align-items: center;
  793    gap: var(--space-2);
  794    padding: 6px 0;
  795    border-bottom: 1px solid var(--border-subtle);
  796    font-size: var(--fs-sm);
  797  }
  798  .limits__list div:last-child {
  799    border-bottom: 0;
  800  }
  801  .limits__list dt {
  802    color: var(--text);
  803  }
  804  .limits__list dd {
  805    margin: 0;
  806    color: var(--text-strong);
  807    font-weight: 600;
  808  }
  809  .help__list {
  810    display: grid;
  811    grid-template-columns: repeat(2, minmax(0, 1fr));
  812    column-gap: var(--space-5);
  813  }
  814  .help__list div {
  815    display: grid;
  816    grid-template-columns: 74px 1fr;
  817    align-items: center;
  818    gap: var(--space-2);
  819    padding: 3px 0;
  820    font-size: var(--fs-xs);
  821  }
  822  .help__list dt {
  823    padding: 1px 6px;
  824    border: 1px solid var(--border-strong);
  825    border-radius: 4px;
  826    background: var(--bg-inset);
  827    color: var(--text-strong);
  828    font-size: var(--fs-2xs);
  829    font-weight: 700;
  830    text-align: center;
  831    white-space: nowrap;
  832  }
  833  .help__list dd {
  834    margin: 0;
  835    color: var(--text);
  836  }
  837  .help__hidden {
  838    margin: auto 0;
  839    text-align: center;
  840    font-size: var(--fs-sm);
  841  }
  842  
  843  /* Laptop: two columns */
  844  @media (max-width: 1400px) {
  845    .teleop__grid {
  846      grid-template-columns: repeat(2, minmax(0, 1fr));
  847      grid-template-rows: none;
  848      grid-template-areas:
  849        "cam     cam"
  850        "kb      cmd"
  851        "kb      cpre"
  852        "thumbs  thumbs"
  853        "robot   status"
  854        "vpre    limits"
  855        "help    help";
  856    }
  857  }
  858  /* Narrow: one column */
  859  @media (max-width: 860px) {
  860    .teleop__grid {
  861      grid-template-columns: minmax(0, 1fr);
  862      grid-template-areas: "cam" "kb" "cmd" "cpre" "thumbs" "robot" "status" "vpre" "limits" "help";
  863    }
  864    .presets__grid,
  865    .cpresets__grid,
  866    .cam-thumbs__row {
  867      grid-template-columns: repeat(2, minmax(0, 1fr));
  868    }
  869    .help__list {
  870      grid-template-columns: minmax(0, 1fr);
  871    }
  872    .kb__main {
  873      grid-template-columns: minmax(0, 1fr);
  874    }
  875    .kb__mods {
  876      flex-direction: row;
  877      flex-wrap: wrap;
  878      justify-content: center;
  879    }
  880  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Teleop page (Stage 13; console layout 2026-10-07): | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | *   main camera          \| keyboard controls \| current command | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | *                        \|                   \| command presets | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | *   camera thumbnails    \| robot status      \| teleop path status | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | *   velocity presets     \| speed limits      \| help | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | * A robot without a teleop path gets the unavailable panel instead of the grid. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | /* Keyboard status line (bottom of the keyboard panel; unavailable panel). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | .kbcard { | Statement / continuation | Contributes .kbcard { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | gap: var(--space-3); | Statement / continuation | Contributes gap: var(--space-3); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | padding: 8px var(--space-3); | Statement / continuation | Contributes padding: 8px var(--space-3); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | background: color-mix(in srgb, var(--tone) 9%, var(--bg-inset)); | Statement / continuation | Contributes background: color-mix(in srgb, var(--tone) 9%, var(--bg-inset)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | border: 1px solid color-mix(in srgb, var(--tone) 40%, var(--border)); | Statement / continuation | Contributes border: 1px solid color-mix(in srgb, var(--tone) 40%, var(--border)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | border-radius: var(--radius-md); | Statement / continuation | Contributes border-radius: var(--radius-md); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | .kbcard svg { | Statement / continuation | Contributes .kbcard svg { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | flex-shrink: 0; | Statement / continuation | Contributes flex-shrink: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | color: var(--tone); | Statement / continuation | Contributes color: var(--tone); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | .kbcard div { | Statement / continuation | Contributes .kbcard div { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | flex-direction: column; | Statement / continuation | Contributes flex-direction: column; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | min-width: 0; | Statement / continuation | Contributes min-width: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | .kbcard strong { | Statement / continuation | Contributes .kbcard strong { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | .kbcard span { | Statement / continuation | Contributes .kbcard span { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | .teleop__unavailable .panel__body { | Statement / continuation | Contributes .teleop__unavailable .panel__body { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | flex-direction: column; | Statement / continuation | Contributes flex-direction: column; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | gap: var(--space-3); | Statement / continuation | Contributes gap: var(--space-3); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | /* ---- Grid ---- */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 45 | .teleop__grid { | Statement / continuation | Contributes .teleop__grid { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | grid-template-columns: repeat(12, minmax(0, 1fr)); | Statement / continuation | Contributes grid-template-columns: repeat(12, minmax(0, 1fr)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | grid-template-rows: minmax(0, 1fr) auto auto auto; | Statement / continuation | Contributes grid-template-rows: minmax(0, 1fr) auto auto auto; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | grid-template-areas: | Statement / continuation | Contributes grid-template-areas: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | "cam    cam    cam    cam    cam    cam    kb     kb     kb     cmd    cmd    cmd" | Statement / continuation | Contributes "cam cam cam cam cam cam kb kb kb cmd cmd cmd" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | "cam    cam    cam    cam    cam    cam    kb     kb     kb     cpre   cpre   cpre" | Statement / continuation | Contributes "cam cam cam cam cam cam kb kb kb cpre cpre cpre" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | "thumbs thumbs thumbs thumbs thumbs thumbs robot  robot  robot  status status status" | Statement / continuation | Contributes "thumbs thumbs thumbs thumbs thumbs thumbs robot robot robot status status status" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | "vpre   vpre   vpre   vpre   limits limits limits help   help   help   help   help"; | Statement / continuation | Contributes "vpre vpre vpre vpre limits limits limits help help help help help"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | gap: var(--space-3); | Statement / continuation | Contributes gap: var(--space-3); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | .ta-cam { grid-area: cam; } | Statement / continuation | Contributes .ta-cam { grid-area: cam; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | .ta-kb { grid-area: kb; } | Statement / continuation | Contributes .ta-kb { grid-area: kb; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | .ta-cmd { grid-area: cmd; } | Statement / continuation | Contributes .ta-cmd { grid-area: cmd; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | .ta-cpresets { grid-area: cpre; } | Statement / continuation | Contributes .ta-cpresets { grid-area: cpre; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | .ta-thumbs { grid-area: thumbs; } | Statement / continuation | Contributes .ta-thumbs { grid-area: thumbs; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | .ta-robot { grid-area: robot; } | Statement / continuation | Contributes .ta-robot { grid-area: robot; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | .ta-status { grid-area: status; } | Statement / continuation | Contributes .ta-status { grid-area: status; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | .ta-presets { grid-area: vpre; } | Statement / continuation | Contributes .ta-presets { grid-area: vpre; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | .ta-limits { grid-area: limits; } | Statement / continuation | Contributes .ta-limits { grid-area: limits; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | .ta-help { grid-area: help; } | Statement / continuation | Contributes .ta-help { grid-area: help; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | .teleop__grid .panel { | Statement / continuation | Contributes .teleop__grid .panel { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | flex-direction: column; | Statement / continuation | Contributes flex-direction: column; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | min-width: 0; | Statement / continuation | Contributes min-width: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 | .teleop__grid .panel__header { | Statement / continuation | Contributes .teleop__grid .panel__header { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | min-height: 44px; | Statement / continuation | Contributes min-height: 44px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | padding: 10px 14px 6px; | Statement / continuation | Contributes padding: 10px 14px 6px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | .teleop__grid .panel__title { | Statement / continuation | Contributes .teleop__grid .panel__title { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | font-size: 14.5px; | Statement / continuation | Contributes font-size: 14.5px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 | .teleop__grid .panel__body { | Statement / continuation | Contributes .teleop__grid .panel__body { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | flex: 1; | Statement / continuation | Contributes flex: 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | flex-direction: column; | Statement / continuation | Contributes flex-direction: column; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | padding: 6px 14px 12px; | Statement / continuation | Contributes padding: 6px 14px 12px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | /* ---- Main camera ---- */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 87 | .cam__head { | Statement / continuation | Contributes .cam__head { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | display: inline-flex; | Statement / continuation | Contributes display: inline-flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | flex-wrap: wrap; | Statement / continuation | Contributes flex-wrap: wrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | justify-content: flex-end; | Statement / continuation | Contributes justify-content: flex-end; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | gap: 6px; | Statement / continuation | Contributes gap: 6px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 | .cam__pick { | Statement / continuation | Contributes .cam__pick { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | position: relative; | Statement / continuation | Contributes position: relative; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | display: inline-flex; | Statement / continuation | Contributes display: inline-flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 100 | .cam__pick svg { | Statement / continuation | Contributes .cam__pick svg { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | position: absolute; | Statement / continuation | Contributes position: absolute; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | right: 6px; | Statement / continuation | Contributes right: 6px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | pointer-events: none; | Statement / continuation | Contributes pointer-events: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 105 | .cam__select { | Statement / continuation | Contributes .cam__select { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | appearance: none; | Statement / continuation | Contributes appearance: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | max-width: 220px; | Statement / continuation | Contributes max-width: 220px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | padding: 4px 26px 4px 10px; | Statement / continuation | Contributes padding: 4px 26px 4px 10px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | border: 1px solid var(--border-strong); | Statement / continuation | Contributes border: 1px solid var(--border-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | border-radius: var(--radius-sm); | Statement / continuation | Contributes border-radius: var(--radius-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | background: var(--bg-inset); | Statement / continuation | Contributes background: var(--bg-inset); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | font: 600 var(--fs-xs) var(--font-ui); | Statement / continuation | Contributes font: 600 var(--fs-xs) var(--font-ui); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | cursor: pointer; | Statement / continuation | Contributes cursor: pointer; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 116 | .cam__select:hover { | Statement / continuation | Contributes .cam__select:hover { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | border-color: var(--accent); | Statement / continuation | Contributes border-color: var(--accent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 | .cam__chip { | Statement / continuation | Contributes .cam__chip { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | padding: 3px 8px; | Statement / continuation | Contributes padding: 3px 8px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | border: 1px solid var(--border-strong); | Statement / continuation | Contributes border: 1px solid var(--border-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | border-radius: var(--radius-sm); | Statement / continuation | Contributes border-radius: var(--radius-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | background: var(--bg-inset); | Statement / continuation | Contributes background: var(--bg-inset); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | color: var(--text); | Statement / continuation | Contributes color: var(--text); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | font-size: var(--fs-2xs); | Statement / continuation | Contributes font-size: var(--fs-2xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | white-space: nowrap; | Statement / continuation | Contributes white-space: nowrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 | .cam__tools { | Statement / continuation | Contributes .cam__tools { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | display: inline-flex; | Statement / continuation | Contributes display: inline-flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | gap: 2px; | Statement / continuation | Contributes gap: 2px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | margin-left: 4px; | Statement / continuation | Contributes margin-left: 4px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 133 | .cam__tool { | Statement / continuation | Contributes .cam__tool { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | place-items: center; | Statement / continuation | Contributes place-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 | width: 30px; | Statement / continuation | Contributes width: 30px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | height: 28px; | Statement / continuation | Contributes height: 28px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | border: 1px solid transparent; | Statement / continuation | Contributes border: 1px solid transparent; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | border-radius: var(--radius-sm); | Statement / continuation | Contributes border-radius: var(--radius-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 | background: transparent; | Statement / continuation | Contributes background: transparent; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | cursor: pointer; | Statement / continuation | Contributes cursor: pointer; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | transition: background var(--dur-fast) var(--ease), color var(--dur-fast) var(--ease); | Statement / continuation | Contributes transition: background var(--dur-fast) var(--ease), color var(--dur-fast) var(--ease); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 145 | .cam__tool:hover:not(:disabled) { | Statement / continuation | Contributes .cam__tool:hover:not(:disabled) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 146 | background: var(--bg-hover); | Statement / continuation | Contributes background: var(--bg-hover); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 149 | .cam__tool--on { | Statement / continuation | Contributes .cam__tool--on { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | border-color: color-mix(in srgb, var(--accent) 60%, transparent); | Statement / continuation | Contributes border-color: color-mix(in srgb, var(--accent) 60%, transparent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 | color: var(--accent-strong); | Statement / continuation | Contributes color: var(--accent-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 152 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 153 | .cam__tool:disabled { | Statement / continuation | Contributes .cam__tool:disabled { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 | opacity: var(--opacity-disabled); | Statement / continuation | Contributes opacity: var(--opacity-disabled); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | cursor: not-allowed; | Statement / continuation | Contributes cursor: not-allowed; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 157 | .cam .panel__body { | Statement / continuation | Contributes .cam .panel__body { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 158 | padding-top: 2px; | Statement / continuation | Contributes padding-top: 2px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 160 | /* The frame is at least 16:9 at the full panel width and grows with the row. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 161 | .cam__frame { | Statement / continuation | Contributes .cam__frame { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 | position: relative; | Statement / continuation | Contributes position: relative; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | flex: 1; | Statement / continuation | Contributes flex: 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | width: 100%; | Statement / continuation | Contributes width: 100%; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | min-height: 0; | Statement / continuation | Contributes min-height: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 | aspect-ratio: 16 / 9; | Statement / continuation | Contributes aspect-ratio: 16 / 9; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | border-radius: var(--radius-md); | Statement / continuation | Contributes border-radius: var(--radius-md); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | overflow: hidden; | Statement / continuation | Contributes overflow: hidden; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | /* Viewfinder: four corner brackets, a fine grid, a soft vignette. Static on purpose: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 170 | * nothing moves while there is no stream, so an empty frame never looks live. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 171 | --cam-mark: color-mix(in srgb, var(--robot-accent) 55%, transparent); | Statement / continuation | Contributes --cam-mark: color-mix(in srgb, var(--robot-accent) 55%, transparent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 | --cam-grid: color-mix(in srgb, var(--border) 40%, transparent); | Statement / continuation | Contributes --cam-grid: color-mix(in srgb, var(--border) 40%, transparent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 173 | background: | Statement / continuation | Contributes background: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 174 | linear-gradient(var(--cam-mark), var(--cam-mark)) left 14px top 14px / 26px 2px no-repeat, | Statement / continuation | Contributes linear-gradient(var(--cam-mark), var(--cam-mark)) left 14px top 14px / 26px 2px no-repeat, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 175 | linear-gradient(var(--cam-mark), var(--cam-mark)) left 14px top 14px / 2px 26px no-repeat, | Statement / continuation | Contributes linear-gradient(var(--cam-mark), var(--cam-mark)) left 14px top 14px / 2px 26px no-repeat, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | linear-gradient(var(--cam-mark), var(--cam-mark)) right 14px top 14px / 26px 2px no-repeat, | Statement / continuation | Contributes linear-gradient(var(--cam-mark), var(--cam-mark)) right 14px top 14px / 26px 2px no-repeat, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | linear-gradient(var(--cam-mark), var(--cam-mark)) right 14px top 14px / 2px 26px no-repeat, | Statement / continuation | Contributes linear-gradient(var(--cam-mark), var(--cam-mark)) right 14px top 14px / 2px 26px no-repeat, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 | linear-gradient(var(--cam-mark), var(--cam-mark)) left 14px bottom 14px / 26px 2px no-repeat, | Statement / continuation | Contributes linear-gradient(var(--cam-mark), var(--cam-mark)) left 14px bottom 14px / 26px 2px no-repeat, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 | linear-gradient(var(--cam-mark), var(--cam-mark)) left 14px bottom 14px / 2px 26px no-repeat, | Statement / continuation | Contributes linear-gradient(var(--cam-mark), var(--cam-mark)) left 14px bottom 14px / 2px 26px no-repeat, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | linear-gradient(var(--cam-mark), var(--cam-mark)) right 14px bottom 14px / 26px 2px no-repeat, | Statement / continuation | Contributes linear-gradient(var(--cam-mark), var(--cam-mark)) right 14px bottom 14px / 26px 2px no-repeat, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | linear-gradient(var(--cam-mark), var(--cam-mark)) right 14px bottom 14px / 2px 26px no-repeat, | Statement / continuation | Contributes linear-gradient(var(--cam-mark), var(--cam-mark)) right 14px bottom 14px / 2px 26px no-repeat, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | radial-gradient(ellipse at center, transparent 45%, color-mix(in srgb, var(--bg-app) 70%, transparent) 100%), | Statement / continuation | Contributes radial-gradient(ellipse at center, transparent 45%, color-mix(in srgb, var(--bg-app) 70%, transparent) 100%), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | repeating-linear-gradient(0deg, var(--cam-grid) 0 1px, transparent 1px 48px), | Statement / continuation | Contributes repeating-linear-gradient(0deg, var(--cam-grid) 0 1px, transparent 1px 48px), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 | repeating-linear-gradient(90deg, var(--cam-grid) 0 1px, transparent 1px 48px), | Statement / continuation | Contributes repeating-linear-gradient(90deg, var(--cam-grid) 0 1px, transparent 1px 48px), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | var(--bg-inset); | Statement / continuation | Contributes var(--bg-inset); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 | border: 1px solid var(--border); | Statement / continuation | Contributes border: 1px solid var(--border); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 | box-shadow: inset 0 0 40px color-mix(in srgb, var(--bg-app) 60%, transparent); | Statement / continuation | Contributes box-shadow: inset 0 0 40px color-mix(in srgb, var(--bg-app) 60%, transparent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 188 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 189 | /* Framing grid (rule of thirds) over the image. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 190 | .cam__frame--grid::after { | Statement / continuation | Contributes .cam__frame--grid::after { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 | content: ""; | Statement / continuation | Contributes content: ""; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 192 | position: absolute; | Statement / continuation | Contributes position: absolute; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 | inset: 0; | Statement / continuation | Contributes inset: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 194 | pointer-events: none; | Statement / continuation | Contributes pointer-events: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 195 | background: | Statement / continuation | Contributes background: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 196 | linear-gradient(90deg, transparent calc(33.33% - 0.5px), var(--framing-line) calc(33.33% - 0.5px) calc(33.33% + 0.5px), transparent calc(33.33% + 0.5px) calc(66.66% - 0.5px), var(--framing-line) calc(66.66% - 0.5px) calc(66.66% + 0.5px), transparent calc(66.66% + 0.5px)), | Statement / continuation | Contributes linear-gradient(90deg, transparent calc(33.33% - 0.5px), var(--framing-line) calc(33.33% - 0.5px) calc(33.33% + 0.5px), transparent calc(33.33% + 0.5… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | linear-gradient(180deg, transparent calc(33.33% - 0.5px), var(--framing-line) calc(33.33% - 0.5px) calc(33.33% + 0.5px), transparent calc(33.33% + 0.5px) calc(66.66% - 0.5px), var(--framing-line) calc(66.66% - 0.5px) calc(66.66% + 0.5px), transparent calc(66.66% + 0.5px)); | Statement / continuation | Contributes linear-gradient(180deg, transparent calc(33.33% - 0.5px), var(--framing-line) calc(33.33% - 0.5px) calc(33.33% + 0.5px), transparent calc(33.33% + 0.… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 199 | .cam__frame:fullscreen { | Statement / continuation | Contributes .cam__frame:fullscreen { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 200 | border-radius: 0; | Statement / continuation | Contributes border-radius: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 201 | aspect-ratio: auto; | Statement / continuation | Contributes aspect-ratio: auto; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 202 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 203 | /* The robot's image fills the frame (4:3 cameras are stretched on purpose). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 204 | .cam__image { | Statement / continuation | Contributes .cam__image { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 | position: absolute; | Statement / continuation | Contributes position: absolute; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 206 | inset: 0; | Statement / continuation | Contributes inset: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 | width: 100%; | Statement / continuation | Contributes width: 100%; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 208 | height: 100%; | Statement / continuation | Contributes height: 100%; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 209 | display: block; | Statement / continuation | Contributes display: block; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 210 | object-fit: fill; | Statement / continuation | Contributes object-fit: fill; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 211 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 212 | .cam__frame canvas.cam__image, | Statement / continuation | Contributes .cam__frame canvas.cam__image, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 | .cam-thumb__frame canvas.cam__image { | Statement / continuation | Contributes .cam-thumb__frame canvas.cam__image { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 214 | width: 100% !important; | Statement / continuation | Contributes width: 100% !important; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 | height: 100% !important; | Statement / continuation | Contributes height: 100% !important; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 217 | .cam__image--stale { | Statement / continuation | Contributes .cam__image--stale { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | opacity: 0.55; | Statement / continuation | Contributes opacity: 0.55; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 219 | filter: grayscale(0.6); | Statement / continuation | Contributes filter: grayscale(0.6); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 220 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 221 | .cam__empty { | Statement / continuation | Contributes .cam__empty { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | position: absolute; | Statement / continuation | Contributes position: absolute; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 223 | inset: 0; | Statement / continuation | Contributes inset: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 224 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 225 | flex-direction: column; | Statement / continuation | Contributes flex-direction: column; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 226 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 227 | justify-content: center; | Statement / continuation | Contributes justify-content: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | gap: 8px; | Statement / continuation | Contributes gap: 8px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 229 | padding: var(--space-4); | Statement / continuation | Contributes padding: var(--space-4); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 230 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 231 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 232 | text-align: center; | Statement / continuation | Contributes text-align: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 233 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 234 | .cam__empty svg { | Statement / continuation | Contributes .cam__empty svg { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 235 | box-sizing: content-box; | Statement / continuation | Contributes box-sizing: content-box; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 236 | padding: 14px; | Statement / continuation | Contributes padding: 14px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 | border-radius: 50%; | Statement / continuation | Contributes border-radius: 50%; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 238 | color: var(--text-faint); | Statement / continuation | Contributes color: var(--text-faint); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 239 | background: color-mix(in srgb, var(--bg-panel) 80%, transparent); | Statement / continuation | Contributes background: color-mix(in srgb, var(--bg-panel) 80%, transparent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 240 | border: 1px solid var(--border); | Statement / continuation | Contributes border: 1px solid var(--border); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 241 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 242 | .cam__hint { | Statement / continuation | Contributes .cam__hint { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 243 | color: var(--text-faint); | Statement / continuation | Contributes color: var(--text-faint); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 244 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 245 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 | /* ---- Camera thumbnails ---- */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 248 | .cam-thumbs__row { | Statement / continuation | Contributes .cam-thumbs__row { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 249 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 250 | grid-template-columns: repeat(4, minmax(0, 1fr)); | Statement / continuation | Contributes grid-template-columns: repeat(4, minmax(0, 1fr)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 251 | gap: var(--space-2); | Statement / continuation | Contributes gap: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 252 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 253 | .cam-thumb { | Statement / continuation | Contributes .cam-thumb { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 254 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 255 | flex-direction: column; | Statement / continuation | Contributes flex-direction: column; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 256 | gap: 6px; | Statement / continuation | Contributes gap: 6px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 257 | padding: 7px; | Statement / continuation | Contributes padding: 7px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 258 | border: 1px solid var(--border-strong); | Statement / continuation | Contributes border: 1px solid var(--border-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 259 | border-radius: var(--radius-md); | Statement / continuation | Contributes border-radius: var(--radius-md); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 260 | background: var(--bg-inset); | Statement / continuation | Contributes background: var(--bg-inset); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 261 | color: var(--text); | Statement / continuation | Contributes color: var(--text); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 262 | font: inherit; | Statement / continuation | Contributes font: inherit; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 263 | text-align: left; | Statement / continuation | Contributes text-align: left; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 264 | cursor: pointer; | Statement / continuation | Contributes cursor: pointer; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 265 | transition: border-color var(--dur-fast) var(--ease), box-shadow var(--dur-fast) var(--ease); | Statement / continuation | Contributes transition: border-color var(--dur-fast) var(--ease), box-shadow var(--dur-fast) var(--ease); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 266 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 267 | .cam-thumb:hover { | Statement / continuation | Contributes .cam-thumb:hover { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 268 | border-color: color-mix(in srgb, var(--accent) 60%, var(--border-strong)); | Statement / continuation | Contributes border-color: color-mix(in srgb, var(--accent) 60%, var(--border-strong)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 269 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 270 | .cam-thumb--active { | Statement / continuation | Contributes .cam-thumb--active { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 271 | border-color: var(--accent-strong); | Statement / continuation | Contributes border-color: var(--accent-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 272 | box-shadow: 0 0 0 1px var(--accent-strong), 0 0 16px var(--accent-glow); | Statement / continuation | Contributes box-shadow: 0 0 0 1px var(--accent-strong), 0 0 16px var(--accent-glow); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 273 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 274 | .cam-thumb--empty { | Statement / continuation | Contributes .cam-thumb--empty { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 275 | cursor: default; | Statement / continuation | Contributes cursor: default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 276 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 277 | .cam-thumb--empty:hover { | Statement / continuation | Contributes .cam-thumb--empty:hover { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 278 | border-color: var(--border-strong); | Statement / continuation | Contributes border-color: var(--border-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 279 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 280 | .cam-thumb__label { | Statement / continuation | Contributes .cam-thumb__label { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 281 | overflow: hidden; | Statement / continuation | Contributes overflow: hidden; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 282 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 283 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 284 | font-weight: 600; | Statement / continuation | Contributes font-weight: 600; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 285 | white-space: nowrap; | Statement / continuation | Contributes white-space: nowrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 286 | text-overflow: ellipsis; | Statement / continuation | Contributes text-overflow: ellipsis; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 287 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 288 | .cam-thumb__frame { | Statement / continuation | Contributes .cam-thumb__frame { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 289 | position: relative; | Statement / continuation | Contributes position: relative; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 290 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 291 | place-items: center; | Statement / continuation | Contributes place-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 292 | aspect-ratio: 16 / 9; | Statement / continuation | Contributes aspect-ratio: 16 / 9; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 293 | overflow: hidden; | Statement / continuation | Contributes overflow: hidden; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 294 | border-radius: var(--radius-sm); | Statement / continuation | Contributes border-radius: var(--radius-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 295 | background: color-mix(in srgb, var(--bg-app) 70%, var(--bg-inset)); | Statement / continuation | Contributes background: color-mix(in srgb, var(--bg-app) 70%, var(--bg-inset)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 296 | color: var(--text-faint); | Statement / continuation | Contributes color: var(--text-faint); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 297 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 298 | .cam-thumb__state { | Statement / continuation | Contributes .cam-thumb__state { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 299 | position: absolute; | Statement / continuation | Contributes position: absolute; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 300 | left: 5px; | Statement / continuation | Contributes left: 5px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 301 | top: 5px; | Statement / continuation | Contributes top: 5px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 302 | padding: 1px 6px; | Statement / continuation | Contributes padding: 1px 6px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 303 | border-radius: 4px; | Statement / continuation | Contributes border-radius: 4px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 304 | background: var(--pill); | Statement / continuation | Contributes background: var(--pill); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 305 | color: var(--pill-text); | Statement / continuation | Contributes color: var(--pill-text); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 306 | font: 700 9.5px/1.5 var(--font-mono); | Statement / continuation | Contributes font: 700 9.5px/1.5 var(--font-mono); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 307 | letter-spacing: 0.06em; | Statement / continuation | Contributes letter-spacing: 0.06em; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 308 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 309 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 310 | /* ---- Keyboard controls ---- */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 311 | .kb__body { | Statement / continuation | Contributes .kb__body { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 312 | gap: var(--space-3); | Statement / continuation | Contributes gap: var(--space-3); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 313 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 314 | .kb__main { | Statement / continuation | Contributes .kb__main { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 315 | flex: 1; | Statement / continuation | Contributes flex: 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 316 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 317 | grid-template-columns: minmax(0, 1fr) auto; | Statement / continuation | Contributes grid-template-columns: minmax(0, 1fr) auto; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 318 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 319 | gap: var(--space-3); | Statement / continuation | Contributes gap: var(--space-3); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 320 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 321 | .kb__pad { | Statement / continuation | Contributes .kb__pad { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 322 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 323 | grid-template-columns: repeat(3, minmax(0, 76px)); | Statement / continuation | Contributes grid-template-columns: repeat(3, minmax(0, 76px)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 324 | grid-template-areas: | Statement / continuation | Contributes grid-template-areas: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 325 | "q     w     e" | Statement / continuation | Contributes "q w e" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 326 | "a     s     d" | Statement / continuation | Contributes "a s d" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 327 | "space space space"; | Statement / continuation | Contributes "space space space"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 328 | justify-content: center; | Statement / continuation | Contributes justify-content: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 329 | gap: 12px 10px; | Statement / continuation | Contributes gap: 12px 10px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 330 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 331 | .kb__q { grid-area: q; } | Statement / continuation | Contributes .kb__q { grid-area: q; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 332 | .kb__w { grid-area: w; } | Statement / continuation | Contributes .kb__w { grid-area: w; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 333 | .kb__e { grid-area: e; } | Statement / continuation | Contributes .kb__e { grid-area: e; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 334 | .kb__a { grid-area: a; } | Statement / continuation | Contributes .kb__a { grid-area: a; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 335 | .kb__s { grid-area: s; } | Statement / continuation | Contributes .kb__s { grid-area: s; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 336 | .kb__d { grid-area: d; } | Statement / continuation | Contributes .kb__d { grid-area: d; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 337 | .kb__space { grid-area: space; margin-top: 6px; } | Statement / continuation | Contributes .kb__space { grid-area: space; margin-top: 6px; } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 338 | .kb__cell { | Statement / continuation | Contributes .kb__cell { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 339 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 340 | justify-content: center; | Statement / continuation | Contributes justify-content: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 341 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 342 | .keycap { | Statement / continuation | Contributes .keycap { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 343 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 344 | flex-direction: column; | Statement / continuation | Contributes flex-direction: column; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 345 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 346 | gap: 4px; | Statement / continuation | Contributes gap: 4px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 347 | text-align: center; | Statement / continuation | Contributes text-align: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 348 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 349 | .keycap__key { | Statement / continuation | Contributes .keycap__key { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 350 | display: inline-grid; | Statement / continuation | Contributes display: inline-grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 351 | place-items: center; | Statement / continuation | Contributes place-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 352 | min-width: 62px; | Statement / continuation | Contributes min-width: 62px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 353 | height: 58px; | Statement / continuation | Contributes height: 58px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 354 | padding: 0 10px; | Statement / continuation | Contributes padding: 0 10px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 355 | border: 1.5px solid var(--accent-strong); | Statement / continuation | Contributes border: 1.5px solid var(--accent-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 356 | border-radius: var(--radius-md); | Statement / continuation | Contributes border-radius: var(--radius-md); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 357 | background: | Statement / continuation | Contributes background: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 358 | linear-gradient(180deg, var(--panel-sheen), transparent 55%), | Statement / continuation | Contributes linear-gradient(180deg, var(--panel-sheen), transparent 55%), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 359 | linear-gradient(180deg, color-mix(in srgb, var(--accent) 26%, var(--bg-inset)), color-mix(in srgb, var(--accent) 8%, var(--bg-inset))); | Statement / continuation | Contributes linear-gradient(180deg, color-mix(in srgb, var(--accent) 26%, var(--bg-inset)), color-mix(in srgb, var(--accent) 8%, var(--bg-inset))); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 360 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 361 | font: 700 22px var(--font-ui); | Statement / continuation | Contributes font: 700 22px var(--font-ui); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 362 | box-shadow: | Statement / continuation | Contributes box-shadow: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 363 | inset 0 1px 0 color-mix(in srgb, var(--text-strong) 14%, transparent), | Statement / continuation | Contributes inset 0 1px 0 color-mix(in srgb, var(--text-strong) 14%, transparent), to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 364 | 0 0 14px color-mix(in srgb, var(--accent) 28%, transparent); | Statement / continuation | Contributes 0 0 14px color-mix(in srgb, var(--accent) 28%, transparent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 365 | transition: transform 60ms ease, background 60ms ease, box-shadow 60ms ease; | Statement / continuation | Contributes transition: transform 60ms ease, background 60ms ease, box-shadow 60ms ease; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 366 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 367 | .keycap__caption { | Statement / continuation | Contributes .keycap__caption { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 368 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 369 | color: var(--text); | Statement / continuation | Contributes color: var(--text); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 370 | white-space: nowrap; | Statement / continuation | Contributes white-space: nowrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 371 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 372 | .keycap__sub { | Statement / continuation | Contributes .keycap__sub { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 373 | font-size: var(--fs-2xs); | Statement / continuation | Contributes font-size: var(--fs-2xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 374 | color: var(--tone-warn); | Statement / continuation | Contributes color: var(--tone-warn); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 375 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 376 | .keycap--active .keycap__key { | Statement / continuation | Contributes .keycap--active .keycap__key { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 377 | background: var(--accent); | Statement / continuation | Contributes background: var(--accent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 378 | color: var(--on-accent); | Statement / continuation | Contributes color: var(--on-accent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 379 | transform: translateY(2px); | Statement / continuation | Contributes transform: translateY(2px); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 380 | box-shadow: 0 0 22px var(--accent-glow); | Statement / continuation | Contributes box-shadow: 0 0 22px var(--accent-glow); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 381 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 382 | .keycap--disabled { | Statement / continuation | Contributes .keycap--disabled { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 383 | opacity: 0.4; | Statement / continuation | Contributes opacity: 0.4; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 384 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 385 | .keycap--disabled .keycap__key { | Statement / continuation | Contributes .keycap--disabled .keycap__key { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 386 | box-shadow: none; | Statement / continuation | Contributes box-shadow: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 387 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 388 | /* Space: one red block, label and caption inside. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 389 | .keycap--stop { | Statement / continuation | Contributes .keycap--stop { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 390 | width: 100%; | Statement / continuation | Contributes width: 100%; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 391 | gap: 2px; | Statement / continuation | Contributes gap: 2px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 392 | padding: 16px 8px; | Statement / continuation | Contributes padding: 16px 8px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 393 | border: 1px solid color-mix(in srgb, var(--tone-error) 80%, white 10%); | Statement / continuation | Contributes border: 1px solid color-mix(in srgb, var(--tone-error) 80%, white 10%); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 394 | border-radius: var(--radius-md); | Statement / continuation | Contributes border-radius: var(--radius-md); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 395 | background: linear-gradient(180deg, color-mix(in srgb, var(--pill-error) 85%, white 6%), color-mix(in srgb, var(--pill-error) 70%, black 10%)); | Statement / continuation | Contributes background: linear-gradient(180deg, color-mix(in srgb, var(--pill-error) 85%, white 6%), color-mix(in srgb, var(--pill-error) 70%, black 10%)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 396 | box-shadow: 0 0 22px color-mix(in srgb, var(--tone-error) 35%, transparent), inset 0 1px 0 color-mix(in srgb, var(--pill-text-light) 18%, transparent); | Statement / continuation | Contributes box-shadow: 0 0 22px color-mix(in srgb, var(--tone-error) 35%, transparent), inset 0 1px 0 color-mix(in srgb, var(--pill-text-light) 18%, transparent… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 397 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 398 | .keycap--stop .keycap__key { | Statement / continuation | Contributes .keycap--stop .keycap__key { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 399 | min-width: 0; | Statement / continuation | Contributes min-width: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 400 | height: auto; | Statement / continuation | Contributes height: auto; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 401 | border: 0; | Statement / continuation | Contributes border: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 402 | background: transparent; | Statement / continuation | Contributes background: transparent; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 403 | box-shadow: none; | Statement / continuation | Contributes box-shadow: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 404 | color: var(--pill-text-light); | Statement / continuation | Contributes color: var(--pill-text-light); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 405 | font-size: 22px; | Statement / continuation | Contributes font-size: 22px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 406 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 407 | .keycap--stop .keycap__caption { | Statement / continuation | Contributes .keycap--stop .keycap__caption { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 408 | color: var(--pill-text-light); | Statement / continuation | Contributes color: var(--pill-text-light); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 409 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 410 | font-weight: 600; | Statement / continuation | Contributes font-weight: 600; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 411 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 412 | .keycap--stop .keycap__sub { | Statement / continuation | Contributes .keycap--stop .keycap__sub { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 413 | color: color-mix(in srgb, var(--pill-text-light) 75%, transparent); | Statement / continuation | Contributes color: color-mix(in srgb, var(--pill-text-light) 75%, transparent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 414 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 415 | .keycap--stop.keycap--active { | Statement / continuation | Contributes .keycap--stop.keycap--active { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 416 | box-shadow: 0 0 0 2px var(--pill-text-light), 0 0 26px color-mix(in srgb, var(--tone-error) 60%, transparent); | Statement / continuation | Contributes box-shadow: 0 0 0 2px var(--pill-text-light), 0 0 26px color-mix(in srgb, var(--tone-error) 60%, transparent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 417 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 418 | /* Modifier keys: label and caption inside one key box. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 419 | .kb__mods { | Statement / continuation | Contributes .kb__mods { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 420 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 421 | flex-direction: column; | Statement / continuation | Contributes flex-direction: column; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 422 | gap: 8px; | Statement / continuation | Contributes gap: 8px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 423 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 424 | padding: 0; | Statement / continuation | Contributes padding: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 425 | list-style: none; | Statement / continuation | Contributes list-style: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 426 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 427 | .keycap--small { | Statement / continuation | Contributes .keycap--small { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 428 | width: 68px; | Statement / continuation | Contributes width: 68px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 429 | gap: 1px; | Statement / continuation | Contributes gap: 1px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 430 | padding: 6px 4px; | Statement / continuation | Contributes padding: 6px 4px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 431 | border: 1.5px solid color-mix(in srgb, var(--accent-strong) 75%, transparent); | Statement / continuation | Contributes border: 1.5px solid color-mix(in srgb, var(--accent-strong) 75%, transparent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 432 | border-radius: var(--radius-md); | Statement / continuation | Contributes border-radius: var(--radius-md); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 433 | background: linear-gradient(180deg, color-mix(in srgb, var(--accent) 16%, var(--bg-inset)), var(--bg-inset)); | Statement / continuation | Contributes background: linear-gradient(180deg, color-mix(in srgb, var(--accent) 16%, var(--bg-inset)), var(--bg-inset)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 434 | box-shadow: 0 0 10px color-mix(in srgb, var(--accent) 18%, transparent); | Statement / continuation | Contributes box-shadow: 0 0 10px color-mix(in srgb, var(--accent) 18%, transparent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 435 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 436 | .keycap--small .keycap__key { | Statement / continuation | Contributes .keycap--small .keycap__key { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 437 | min-width: 0; | Statement / continuation | Contributes min-width: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 438 | height: auto; | Statement / continuation | Contributes height: auto; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 439 | padding: 0; | Statement / continuation | Contributes padding: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 440 | border: 0; | Statement / continuation | Contributes border: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 441 | background: transparent; | Statement / continuation | Contributes background: transparent; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 442 | box-shadow: none; | Statement / continuation | Contributes box-shadow: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 443 | font-size: 16px; | Statement / continuation | Contributes font-size: 16px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 444 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 445 | .keycap--small .keycap__caption { | Statement / continuation | Contributes .keycap--small .keycap__caption { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 446 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 447 | font-size: var(--fs-2xs); | Statement / continuation | Contributes font-size: var(--fs-2xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 448 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 449 | .keycap--small.keycap--active { | Statement / continuation | Contributes .keycap--small.keycap--active { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 450 | background: var(--accent); | Statement / continuation | Contributes background: var(--accent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 451 | box-shadow: 0 0 18px var(--accent-glow); | Statement / continuation | Contributes box-shadow: 0 0 18px var(--accent-glow); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 452 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 453 | .keycap--small.keycap--active .keycap__key { | Statement / continuation | Contributes .keycap--small.keycap--active .keycap__key { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 454 | transform: none; | Statement / continuation | Contributes transform: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 455 | background: transparent; | Statement / continuation | Contributes background: transparent; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 456 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 457 | .keycap--small.keycap--active .keycap__caption { | Statement / continuation | Contributes .keycap--small.keycap--active .keycap__caption { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 458 | color: var(--on-accent); | Statement / continuation | Contributes color: var(--on-accent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 459 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 460 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 461 | /* ---- Current command ---- */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 462 | .cmd .panel__body { | Statement / continuation | Contributes .cmd .panel__body { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 463 | gap: 4px; | Statement / continuation | Contributes gap: 4px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 464 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 465 | .cmd__name { | Statement / continuation | Contributes .cmd__name { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 466 | margin: 0 0 2px; | Statement / continuation | Contributes margin: 0 0 2px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 467 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 468 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 469 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 470 | .cmd__name strong { | Statement / continuation | Contributes .cmd__name strong { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 471 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 472 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 473 | .cmd-axis { | Statement / continuation | Contributes .cmd-axis { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 474 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 475 | grid-template-columns: 112px minmax(0, 1fr); | Statement / continuation | Contributes grid-template-columns: 112px minmax(0, 1fr); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 476 | align-items: end; | Statement / continuation | Contributes align-items: end; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 477 | gap: var(--space-4); | Statement / continuation | Contributes gap: var(--space-4); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 478 | padding: 6px 0; | Statement / continuation | Contributes padding: 6px 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 479 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 480 | .cmd-axis__value { | Statement / continuation | Contributes .cmd-axis__value { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 481 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 482 | flex-direction: column; | Statement / continuation | Contributes flex-direction: column; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 483 | gap: 4px; | Statement / continuation | Contributes gap: 4px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 484 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 485 | .cmd-axis__label { | Statement / continuation | Contributes .cmd-axis__label { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 486 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 487 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 488 | white-space: nowrap; | Statement / continuation | Contributes white-space: nowrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 489 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 490 | .cmd-axis__number { | Statement / continuation | Contributes .cmd-axis__number { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 491 | padding: 4px 10px; | Statement / continuation | Contributes padding: 4px 10px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 492 | border: 1px solid var(--border-strong); | Statement / continuation | Contributes border: 1px solid var(--border-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 493 | border-radius: var(--radius-sm); | Statement / continuation | Contributes border-radius: var(--radius-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 494 | background: var(--bg-inset); | Statement / continuation | Contributes background: var(--bg-inset); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 495 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 496 | font-size: 22px; | Statement / continuation | Contributes font-size: 22px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 497 | font-weight: 700; | Statement / continuation | Contributes font-weight: 700; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 498 | line-height: 1.25; | Statement / continuation | Contributes line-height: 1.25; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 499 | letter-spacing: -0.02em; | Statement / continuation | Contributes letter-spacing: -0.02em; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 500 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 501 | .cmd-axis__number small { | Statement / continuation | Contributes .cmd-axis__number small { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 502 | display: none; | Statement / continuation | Contributes display: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 503 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 504 | .cmd-axis__scale { | Statement / continuation | Contributes .cmd-axis__scale { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 505 | padding-bottom: 2px; | Statement / continuation | Contributes padding-bottom: 2px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 506 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 507 | .cmd-axis .metric__track::before { | Statement / continuation | Contributes .cmd-axis .metric__track::before { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 508 | height: 4px; | Statement / continuation | Contributes height: 4px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 509 | margin-top: -2px; | Statement / continuation | Contributes margin-top: -2px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 510 | border-radius: var(--radius-pill); | Statement / continuation | Contributes border-radius: var(--radius-pill); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 511 | background: color-mix(in srgb, var(--border-strong) 80%, transparent); | Statement / continuation | Contributes background: color-mix(in srgb, var(--border-strong) 80%, transparent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 512 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 513 | .cmd-axis .metric__tick { | Statement / continuation | Contributes .cmd-axis .metric__tick { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 514 | display: none; | Statement / continuation | Contributes display: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 515 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 516 | .cmd-axis__fill { | Statement / continuation | Contributes .cmd-axis__fill { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 517 | position: absolute; | Statement / continuation | Contributes position: absolute; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 518 | top: 50%; | Statement / continuation | Contributes top: 50%; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 519 | height: 4px; | Statement / continuation | Contributes height: 4px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 520 | margin-top: -2px; | Statement / continuation | Contributes margin-top: -2px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 521 | border-radius: var(--radius-pill); | Statement / continuation | Contributes border-radius: var(--radius-pill); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 522 | background: color-mix(in srgb, var(--metric-color) 70%, transparent); | Statement / continuation | Contributes background: color-mix(in srgb, var(--metric-color) 70%, transparent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 523 | transition: left 0.15s linear, width 0.15s linear; | Statement / continuation | Contributes transition: left 0.15s linear, width 0.15s linear; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 524 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 525 | .cmd-axis .metric__marker { | Statement / continuation | Contributes .cmd-axis .metric__marker { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 526 | width: 10px; | Statement / continuation | Contributes width: 10px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 527 | height: 20px; | Statement / continuation | Contributes height: 20px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 528 | margin-left: -5px; | Statement / continuation | Contributes margin-left: -5px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 529 | border-radius: 3px; | Statement / continuation | Contributes border-radius: 3px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 530 | background: var(--metric-color); | Statement / continuation | Contributes background: var(--metric-color); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 531 | box-shadow: 0 0 0 2px var(--bg-panel), 0 0 12px var(--metric-color); | Statement / continuation | Contributes box-shadow: 0 0 0 2px var(--bg-panel), 0 0 12px var(--metric-color); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 532 | transition: left 0.15s linear; | Statement / continuation | Contributes transition: left 0.15s linear; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 533 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 534 | .cmd-axis__ends { | Statement / continuation | Contributes .cmd-axis__ends { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 535 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 536 | justify-content: space-between; | Statement / continuation | Contributes justify-content: space-between; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 537 | margin-top: 6px; | Statement / continuation | Contributes margin-top: 6px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 538 | font-size: var(--fs-2xs); | Statement / continuation | Contributes font-size: var(--fs-2xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 539 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 540 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 541 | .cmd__reported { | Statement / continuation | Contributes .cmd__reported { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 542 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 543 | flex-wrap: wrap; | Statement / continuation | Contributes flex-wrap: wrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 544 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 545 | gap: 4px var(--space-2); | Statement / continuation | Contributes gap: 4px var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 546 | margin-top: 4px; | Statement / continuation | Contributes margin-top: 4px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 547 | padding-top: 8px; | Statement / continuation | Contributes padding-top: 8px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 548 | border-top: 1px solid var(--border); | Statement / continuation | Contributes border-top: 1px solid var(--border); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 549 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 550 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 551 | .cmd__subhead { | Statement / continuation | Contributes .cmd__subhead { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 552 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 553 | font-size: var(--fs-2xs); | Statement / continuation | Contributes font-size: var(--fs-2xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 554 | font-weight: var(--fw-medium); | Statement / continuation | Contributes font-weight: var(--fw-medium); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 555 | letter-spacing: 0.06em; | Statement / continuation | Contributes letter-spacing: 0.06em; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 556 | text-transform: uppercase; | Statement / continuation | Contributes text-transform: uppercase; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 557 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 558 | .cmd__values { | Statement / continuation | Contributes .cmd__values { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 559 | flex: 1; | Statement / continuation | Contributes flex: 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 560 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 561 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 562 | .cmd__values--stale { | Statement / continuation | Contributes .cmd__values--stale { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 563 | color: var(--tone-stale); | Statement / continuation | Contributes color: var(--tone-stale); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 564 | text-decoration: line-through dotted; | Statement / continuation | Contributes text-decoration: line-through dotted; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 565 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 566 | .cmd__empty { | Statement / continuation | Contributes .cmd__empty { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 567 | flex: 1; | Statement / continuation | Contributes flex: 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 568 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 569 | .cmd__foot { | Statement / continuation | Contributes .cmd__foot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 570 | margin: 2px 0 0; | Statement / continuation | Contributes margin: 2px 0 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 571 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 572 | font-size: var(--fs-2xs); | Statement / continuation | Contributes font-size: var(--fs-2xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 573 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 574 | .cmd__clamped { | Statement / continuation | Contributes .cmd__clamped { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 575 | color: var(--tone-warn); | Statement / continuation | Contributes color: var(--tone-warn); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 576 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 577 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 578 | /* ---- Command presets ---- */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 579 | .cpresets__grid { | Statement / continuation | Contributes .cpresets__grid { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 580 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 581 | grid-template-columns: repeat(3, minmax(0, 1fr)); | Statement / continuation | Contributes grid-template-columns: repeat(3, minmax(0, 1fr)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 582 | gap: var(--space-2); | Statement / continuation | Contributes gap: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 583 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 584 | .cpreset { | Statement / continuation | Contributes .cpreset { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 585 | display: inline-flex; | Statement / continuation | Contributes display: inline-flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 586 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 587 | justify-content: center; | Statement / continuation | Contributes justify-content: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 588 | gap: 7px; | Statement / continuation | Contributes gap: 7px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 589 | min-height: 38px; | Statement / continuation | Contributes min-height: 38px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 590 | padding: 0 8px; | Statement / continuation | Contributes padding: 0 8px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 591 | border: 1px solid var(--border-strong); | Statement / continuation | Contributes border: 1px solid var(--border-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 592 | border-radius: var(--radius-sm); | Statement / continuation | Contributes border-radius: var(--radius-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 593 | background: var(--bg-inset); | Statement / continuation | Contributes background: var(--bg-inset); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 594 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 595 | font: 500 var(--fs-sm) var(--font-ui); | Statement / continuation | Contributes font: 500 var(--fs-sm) var(--font-ui); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 596 | white-space: nowrap; | Statement / continuation | Contributes white-space: nowrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 597 | user-select: none; | Statement / continuation | Contributes user-select: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 598 | touch-action: none; | Statement / continuation | Contributes touch-action: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 599 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 600 | .cpreset svg { | Statement / continuation | Contributes .cpreset svg { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 601 | flex-shrink: 0; | Statement / continuation | Contributes flex-shrink: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 602 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 603 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 604 | button.cpreset { | Statement / continuation | Contributes button.cpreset { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 605 | cursor: pointer; | Statement / continuation | Contributes cursor: pointer; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 606 | transition: background var(--dur-fast) var(--ease), border-color var(--dur-fast) var(--ease); | Statement / continuation | Contributes transition: background var(--dur-fast) var(--ease), border-color var(--dur-fast) var(--ease); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 607 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 608 | button.cpreset:hover:not(:disabled) { | Statement / continuation | Contributes button.cpreset:hover:not(:disabled) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 609 | background: var(--bg-hover); | Statement / continuation | Contributes background: var(--bg-hover); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 610 | border-color: color-mix(in srgb, var(--accent) 50%, var(--border-strong)); | Statement / continuation | Contributes border-color: color-mix(in srgb, var(--accent) 50%, var(--border-strong)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 611 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 612 | button.cpreset:disabled { | Statement / continuation | Contributes button.cpreset:disabled { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 613 | opacity: var(--opacity-disabled); | Statement / continuation | Contributes opacity: var(--opacity-disabled); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 614 | cursor: not-allowed; | Statement / continuation | Contributes cursor: not-allowed; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 615 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 616 | .cpreset--factor { | Statement / continuation | Contributes .cpreset--factor { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 617 | cursor: default; | Statement / continuation | Contributes cursor: default; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 618 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 619 | .cpreset--on { | Statement / continuation | Contributes .cpreset--on { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 620 | border-color: var(--accent-strong); | Statement / continuation | Contributes border-color: var(--accent-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 621 | background: linear-gradient(180deg, color-mix(in srgb, var(--accent) 34%, transparent), color-mix(in srgb, var(--accent) 14%, transparent)), var(--bg-inset); | Statement / continuation | Contributes background: linear-gradient(180deg, color-mix(in srgb, var(--accent) 34%, transparent), color-mix(in srgb, var(--accent) 14%, transparent)), var(--bg… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 622 | box-shadow: 0 0 14px color-mix(in srgb, var(--accent) 30%, transparent); | Statement / continuation | Contributes box-shadow: 0 0 14px color-mix(in srgb, var(--accent) 30%, transparent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 623 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 624 | .cpreset--on svg { | Statement / continuation | Contributes .cpreset--on svg { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 625 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 626 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 627 | .cpreset--stop svg { | Statement / continuation | Contributes .cpreset--stop svg { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 628 | color: var(--tone-error); | Statement / continuation | Contributes color: var(--tone-error); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 629 | fill: var(--tone-error); | Statement / continuation | Contributes fill: var(--tone-error); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 630 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 631 | .cpreset--stop.cpreset--on { | Statement / continuation | Contributes .cpreset--stop.cpreset--on { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 632 | border-color: var(--tone-error); | Statement / continuation | Contributes border-color: var(--tone-error); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 633 | background: color-mix(in srgb, var(--tone-error) 22%, var(--bg-inset)); | Statement / continuation | Contributes background: color-mix(in srgb, var(--tone-error) 22%, var(--bg-inset)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 634 | box-shadow: 0 0 14px color-mix(in srgb, var(--tone-error) 30%, transparent); | Statement / continuation | Contributes box-shadow: 0 0 14px color-mix(in srgb, var(--tone-error) 30%, transparent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 635 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 636 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 637 | /* ---- Robot status ---- */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 638 | .rstat__row { | Statement / continuation | Contributes .rstat__row { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 639 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 640 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 641 | justify-content: space-between; | Statement / continuation | Contributes justify-content: space-between; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 642 | gap: var(--space-3); | Statement / continuation | Contributes gap: var(--space-3); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 643 | min-height: 30px; | Statement / continuation | Contributes min-height: 30px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 644 | border-bottom: 1px solid var(--border-subtle); | Statement / continuation | Contributes border-bottom: 1px solid var(--border-subtle); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 645 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 646 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 647 | .rstat__row:last-child { | Statement / continuation | Contributes .rstat__row:last-child { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 648 | border-bottom: 0; | Statement / continuation | Contributes border-bottom: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 649 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 650 | .rstat__label { | Statement / continuation | Contributes .rstat__label { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 651 | display: inline-flex; | Statement / continuation | Contributes display: inline-flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 652 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 653 | gap: 9px; | Statement / continuation | Contributes gap: 9px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 654 | color: var(--text); | Statement / continuation | Contributes color: var(--text); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 655 | white-space: nowrap; | Statement / continuation | Contributes white-space: nowrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 656 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 657 | .rstat__label svg { | Statement / continuation | Contributes .rstat__label svg { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 658 | color: var(--tone-ok); | Statement / continuation | Contributes color: var(--tone-ok); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 659 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 660 | .rstat__value { | Statement / continuation | Contributes .rstat__value { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 661 | display: inline-flex; | Statement / continuation | Contributes display: inline-flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 662 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 663 | gap: var(--space-2); | Statement / continuation | Contributes gap: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 664 | min-width: 0; | Statement / continuation | Contributes min-width: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 665 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 666 | text-align: right; | Statement / continuation | Contributes text-align: right; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 667 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 668 | .rstat__badges { | Statement / continuation | Contributes .rstat__badges { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 669 | display: inline-flex; | Statement / continuation | Contributes display: inline-flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 670 | flex-wrap: wrap; | Statement / continuation | Contributes flex-wrap: wrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 671 | justify-content: flex-end; | Statement / continuation | Contributes justify-content: flex-end; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 672 | gap: 4px; | Statement / continuation | Contributes gap: 4px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 673 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 674 | .rstat__badges .source-badge { | Statement / continuation | Contributes .rstat__badges .source-badge { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 675 | padding: 1px 7px; | Statement / continuation | Contributes padding: 1px 7px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 676 | font-size: 9.5px; | Statement / continuation | Contributes font-size: 9.5px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 677 | box-shadow: none; | Statement / continuation | Contributes box-shadow: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 678 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 679 | .rstat__bar { | Statement / continuation | Contributes .rstat__bar { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 680 | position: relative; | Statement / continuation | Contributes position: relative; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 681 | width: 110px; | Statement / continuation | Contributes width: 110px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 682 | height: 7px; | Statement / continuation | Contributes height: 7px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 683 | overflow: hidden; | Statement / continuation | Contributes overflow: hidden; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 684 | border-radius: var(--radius-pill); | Statement / continuation | Contributes border-radius: var(--radius-pill); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 685 | background: var(--bg-inset); | Statement / continuation | Contributes background: var(--bg-inset); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 686 | border: 1px solid var(--border); | Statement / continuation | Contributes border: 1px solid var(--border); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 687 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 688 | .rstat__bar span { | Statement / continuation | Contributes .rstat__bar span { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 689 | position: absolute; | Statement / continuation | Contributes position: absolute; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 690 | inset: 0 auto 0 0; | Statement / continuation | Contributes inset: 0 auto 0 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 691 | border-radius: inherit; | Statement / continuation | Contributes border-radius: inherit; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 692 | background: linear-gradient(90deg, color-mix(in srgb, var(--tone-ok) 70%, transparent), var(--tone-ok)); | Statement / continuation | Contributes background: linear-gradient(90deg, color-mix(in srgb, var(--tone-ok) 70%, transparent), var(--tone-ok)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 693 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 694 | .rstat__link { | Statement / continuation | Contributes .rstat__link { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 695 | color: var(--tone); | Statement / continuation | Contributes color: var(--tone); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 696 | font-weight: 600; | Statement / continuation | Contributes font-weight: 600; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 697 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 698 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 699 | /* ---- Teleop path status ---- */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 700 | .tstat .flag { | Statement / continuation | Contributes .tstat .flag { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 701 | min-height: 30px; | Statement / continuation | Contributes min-height: 30px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 702 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 703 | .tstat .flag__label { | Statement / continuation | Contributes .tstat .flag__label { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 704 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 705 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 706 | .tstat .sdot { | Statement / continuation | Contributes .tstat .sdot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 707 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 708 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 709 | .tstat__foot { | Statement / continuation | Contributes .tstat__foot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 710 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 711 | flex-wrap: wrap; | Statement / continuation | Contributes flex-wrap: wrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 712 | gap: 2px var(--space-3); | Statement / continuation | Contributes gap: 2px var(--space-3); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 713 | margin: auto 0 0; | Statement / continuation | Contributes margin: auto 0 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 714 | padding-top: 6px; | Statement / continuation | Contributes padding-top: 6px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 715 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 716 | font-size: var(--fs-2xs); | Statement / continuation | Contributes font-size: var(--fs-2xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 717 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 718 | .tstat__fresh { | Statement / continuation | Contributes .tstat__fresh { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 719 | color: var(--tone-ok); | Statement / continuation | Contributes color: var(--tone-ok); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 720 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 721 | .tstat__stale { | Statement / continuation | Contributes .tstat__stale { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 722 | color: var(--tone-stale); | Statement / continuation | Contributes color: var(--tone-stale); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 723 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 724 | .tstat__reason { | Statement / continuation | Contributes .tstat__reason { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 725 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 726 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 727 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 728 | /* ---- Velocity presets ---- */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 729 | .presets__grid { | Statement / continuation | Contributes .presets__grid { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 730 | flex: 1; | Statement / continuation | Contributes flex: 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 731 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 732 | grid-template-columns: repeat(4, minmax(0, 1fr)); | Statement / continuation | Contributes grid-template-columns: repeat(4, minmax(0, 1fr)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 733 | gap: var(--space-2); | Statement / continuation | Contributes gap: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 734 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 735 | .preset { | Statement / continuation | Contributes .preset { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 736 | display: flex; | Statement / continuation | Contributes display: flex; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 737 | flex-direction: column; | Statement / continuation | Contributes flex-direction: column; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 738 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 739 | justify-content: center; | Statement / continuation | Contributes justify-content: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 740 | gap: 5px; | Statement / continuation | Contributes gap: 5px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 741 | padding: 8px 4px; | Statement / continuation | Contributes padding: 8px 4px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 742 | border: 1px solid var(--border-strong); | Statement / continuation | Contributes border: 1px solid var(--border-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 743 | border-radius: var(--radius-md); | Statement / continuation | Contributes border-radius: var(--radius-md); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 744 | background: var(--bg-inset); | Statement / continuation | Contributes background: var(--bg-inset); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 745 | color: var(--text); | Statement / continuation | Contributes color: var(--text); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 746 | font: inherit; | Statement / continuation | Contributes font: inherit; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 747 | cursor: pointer; | Statement / continuation | Contributes cursor: pointer; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 748 | transition: background var(--dur-fast) var(--ease), border-color var(--dur-fast) var(--ease), box-shadow var(--dur-fast) var(--ease); | Statement / continuation | Contributes transition: background var(--dur-fast) var(--ease), border-color var(--dur-fast) var(--ease), box-shadow var(--dur-fast) var(--ease); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 749 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 750 | .preset__name { | Statement / continuation | Contributes .preset__name { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 751 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 752 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 753 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 754 | .preset svg { | Statement / continuation | Contributes .preset svg { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 755 | color: var(--text); | Statement / continuation | Contributes color: var(--text); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 756 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 757 | .preset__speed { | Statement / continuation | Contributes .preset__speed { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 758 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 759 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 760 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 761 | .preset small { | Statement / continuation | Contributes .preset small { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 762 | color: var(--text-faint); | Statement / continuation | Contributes color: var(--text-faint); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 763 | font-size: var(--fs-2xs); | Statement / continuation | Contributes font-size: var(--fs-2xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 764 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 765 | .preset:hover:not(:disabled) { | Statement / continuation | Contributes .preset:hover:not(:disabled) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 766 | background: var(--bg-hover); | Statement / continuation | Contributes background: var(--bg-hover); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 767 | border-color: color-mix(in srgb, var(--accent) 50%, var(--border-strong)); | Statement / continuation | Contributes border-color: color-mix(in srgb, var(--accent) 50%, var(--border-strong)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 768 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 769 | .preset--active { | Statement / continuation | Contributes .preset--active { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 770 | border-color: var(--accent-strong); | Statement / continuation | Contributes border-color: var(--accent-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 771 | background: linear-gradient(180deg, color-mix(in srgb, var(--accent) 34%, transparent), color-mix(in srgb, var(--accent) 12%, transparent)), var(--bg-inset); | Statement / continuation | Contributes background: linear-gradient(180deg, color-mix(in srgb, var(--accent) 34%, transparent), color-mix(in srgb, var(--accent) 12%, transparent)), var(--bg… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 772 | box-shadow: 0 0 0 1px var(--accent-strong), 0 0 18px color-mix(in srgb, var(--accent) 32%, transparent); | Statement / continuation | Contributes box-shadow: 0 0 0 1px var(--accent-strong), 0 0 18px color-mix(in srgb, var(--accent) 32%, transparent); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 773 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 774 | .preset--active svg { | Statement / continuation | Contributes .preset--active svg { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 775 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 776 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 777 | .preset:disabled { | Statement / continuation | Contributes .preset:disabled { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 778 | cursor: not-allowed; | Statement / continuation | Contributes cursor: not-allowed; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 779 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 780 | .preset:disabled .preset__speed { | Statement / continuation | Contributes .preset:disabled .preset__speed { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 781 | color: var(--text-muted); | Statement / continuation | Contributes color: var(--text-muted); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 782 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 783 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 784 | /* ---- Speed limits + help ---- */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 785 | .limits__list, | Statement / continuation | Contributes .limits__list, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 786 | .help__list { | Statement / continuation | Contributes .help__list { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 787 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 788 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 789 | .limits__list div { | Statement / continuation | Contributes .limits__list div { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 790 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 791 | grid-template-columns: 1fr auto; | Statement / continuation | Contributes grid-template-columns: 1fr auto; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 792 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 793 | gap: var(--space-2); | Statement / continuation | Contributes gap: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 794 | padding: 6px 0; | Statement / continuation | Contributes padding: 6px 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 795 | border-bottom: 1px solid var(--border-subtle); | Statement / continuation | Contributes border-bottom: 1px solid var(--border-subtle); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 796 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 797 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 798 | .limits__list div:last-child { | Statement / continuation | Contributes .limits__list div:last-child { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 799 | border-bottom: 0; | Statement / continuation | Contributes border-bottom: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 800 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 801 | .limits__list dt { | Statement / continuation | Contributes .limits__list dt { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 802 | color: var(--text); | Statement / continuation | Contributes color: var(--text); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 803 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 804 | .limits__list dd { | Statement / continuation | Contributes .limits__list dd { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 805 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 806 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 807 | font-weight: 600; | Statement / continuation | Contributes font-weight: 600; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 808 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 809 | .help__list { | Statement / continuation | Contributes .help__list { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 810 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 811 | grid-template-columns: repeat(2, minmax(0, 1fr)); | Statement / continuation | Contributes grid-template-columns: repeat(2, minmax(0, 1fr)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 812 | column-gap: var(--space-5); | Statement / continuation | Contributes column-gap: var(--space-5); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 813 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 814 | .help__list div { | Statement / continuation | Contributes .help__list div { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 815 | display: grid; | Statement / continuation | Contributes display: grid; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 816 | grid-template-columns: 74px 1fr; | Statement / continuation | Contributes grid-template-columns: 74px 1fr; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 817 | align-items: center; | Statement / continuation | Contributes align-items: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 818 | gap: var(--space-2); | Statement / continuation | Contributes gap: var(--space-2); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 819 | padding: 3px 0; | Statement / continuation | Contributes padding: 3px 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 820 | font-size: var(--fs-xs); | Statement / continuation | Contributes font-size: var(--fs-xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 821 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 822 | .help__list dt { | Statement / continuation | Contributes .help__list dt { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 823 | padding: 1px 6px; | Statement / continuation | Contributes padding: 1px 6px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 824 | border: 1px solid var(--border-strong); | Statement / continuation | Contributes border: 1px solid var(--border-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 825 | border-radius: 4px; | Statement / continuation | Contributes border-radius: 4px; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 826 | background: var(--bg-inset); | Statement / continuation | Contributes background: var(--bg-inset); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 827 | color: var(--text-strong); | Statement / continuation | Contributes color: var(--text-strong); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 828 | font-size: var(--fs-2xs); | Statement / continuation | Contributes font-size: var(--fs-2xs); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 829 | font-weight: 700; | Statement / continuation | Contributes font-weight: 700; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 830 | text-align: center; | Statement / continuation | Contributes text-align: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 831 | white-space: nowrap; | Statement / continuation | Contributes white-space: nowrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 832 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 833 | .help__list dd { | Statement / continuation | Contributes .help__list dd { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 834 | margin: 0; | Statement / continuation | Contributes margin: 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 835 | color: var(--text); | Statement / continuation | Contributes color: var(--text); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 836 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 837 | .help__hidden { | Statement / continuation | Contributes .help__hidden { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 838 | margin: auto 0; | Statement / continuation | Contributes margin: auto 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 839 | text-align: center; | Statement / continuation | Contributes text-align: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 840 | font-size: var(--fs-sm); | Statement / continuation | Contributes font-size: var(--fs-sm); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 841 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 842 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 843 | /* Laptop: two columns */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 844 | @media (max-width: 1400px) { | Statement / continuation | Contributes @media (max-width: 1400px) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 845 | .teleop__grid { | Statement / continuation | Contributes .teleop__grid { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 846 | grid-template-columns: repeat(2, minmax(0, 1fr)); | Statement / continuation | Contributes grid-template-columns: repeat(2, minmax(0, 1fr)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 847 | grid-template-rows: none; | Statement / continuation | Contributes grid-template-rows: none; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 848 | grid-template-areas: | Statement / continuation | Contributes grid-template-areas: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 849 | "cam     cam" | Statement / continuation | Contributes "cam cam" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 850 | "kb      cmd" | Statement / continuation | Contributes "kb cmd" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 851 | "kb      cpre" | Statement / continuation | Contributes "kb cpre" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 852 | "thumbs  thumbs" | Statement / continuation | Contributes "thumbs thumbs" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 853 | "robot   status" | Statement / continuation | Contributes "robot status" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 854 | "vpre    limits" | Statement / continuation | Contributes "vpre limits" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 855 | "help    help"; | Statement / continuation | Contributes "help help"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 856 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 857 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 858 | /* Narrow: one column */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 859 | @media (max-width: 860px) { | Statement / continuation | Contributes @media (max-width: 860px) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 860 | .teleop__grid { | Statement / continuation | Contributes .teleop__grid { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 861 | grid-template-columns: minmax(0, 1fr); | Statement / continuation | Contributes grid-template-columns: minmax(0, 1fr); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 862 | grid-template-areas: "cam" "kb" "cmd" "cpre" "thumbs" "robot" "status" "vpre" "limits" "help"; | Statement / continuation | Contributes grid-template-areas: "cam" "kb" "cmd" "cpre" "thumbs" "robot" "status" "vpre" "limits" "help"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 863 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 864 | .presets__grid, | Statement / continuation | Contributes .presets__grid, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 865 | .cpresets__grid, | Statement / continuation | Contributes .cpresets__grid, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 866 | .cam-thumbs__row { | Statement / continuation | Contributes .cam-thumbs__row { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 867 | grid-template-columns: repeat(2, minmax(0, 1fr)); | Statement / continuation | Contributes grid-template-columns: repeat(2, minmax(0, 1fr)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 868 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 869 | .help__list { | Statement / continuation | Contributes .help__list { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 870 | grid-template-columns: minmax(0, 1fr); | Statement / continuation | Contributes grid-template-columns: minmax(0, 1fr); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 871 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 872 | .kb__main { | Statement / continuation | Contributes .kb__main { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 873 | grid-template-columns: minmax(0, 1fr); | Statement / continuation | Contributes grid-template-columns: minmax(0, 1fr); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 874 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 875 | .kb__mods { | Statement / continuation | Contributes .kb__mods { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 876 | flex-direction: row; | Statement / continuation | Contributes flex-direction: row; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 877 | flex-wrap: wrap; | Statement / continuation | Contributes flex-wrap: wrap; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 878 | justify-content: center; | Statement / continuation | Contributes justify-content: center; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 879 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 880 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

