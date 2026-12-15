# Source atlas · Part 50

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_049.md) · [Next part](part_051.md)

<a id="f-5c769dd0c8b383"></a>

#### 10.443 Booster_T2/dashboard/frontend/package-lock.json

- Package and format — · json · browser / Node.js build. 1362 lines.
- Role package lock — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "name": "booster-t2-dashboard",
    3    "version": "0.1.0",
    4    "lockfileVersion": 3,
    5    "requires": true,
    6    "packages": {
    7      "": {
    8        "name": "booster-t2-dashboard",
    9        "version": "0.1.0",
   10        "dependencies": {
   11          "@fontsource-variable/inter": "^5.3.0",
   12          "@fontsource-variable/jetbrains-mono": "^5.3.0",
   13          "lucide-react": "^1.50.0",
   14          "react": "^19.3.0",
   15          "react-dom": "^19.3.0",
   16          "react-router-dom": "^7.18.4",
   17          "zustand": "^5.0.15"
   18        },
   19        "devDependencies": {
   20          "@types/node": "^22.20.5",
   21          "@types/react": "^19.3.0",
   22          "@types/react-dom": "^19.3.0",
   23          "@vitejs/plugin-react": "^6.1.1",
   24          "typescript": "~5.9.3",
   25          "vite": "^8.3.0",
   26          "vitest": "^5.0.3"
   27        }
   28      },
   29      "node_modules/@fontsource-variable/inter": {
   30        "version": "5.3.0",
   31        "resolved": "https://registry.npmjs.org/@fontsource-variable/inter/-/inter-5.3.0.tgz",
   32        "integrity": "sha512-OupL48va4JNofb97w6NYeF9S7W/kHNKM0Er8Dem5nqi4jeOLrVJDoE8tZEpnMJmtkvNbB1EIPPwHcdkF6b1oUA==",
   33        "license": "OFL-1.1",
   34        "funding": {
   35          "url": "https://github.com/sponsors/ayuhito"
   36        }
   37      },
   38      "node_modules/@fontsource-variable/jetbrains-mono": {
   39        "version": "5.3.0",
   40        "resolved": "https://registry.npmjs.org/@fontsource-variable/jetbrains-mono/-/jetbrains-mono-5.3.0.tgz",
   41        "integrity": "sha512-F32xpS2NsGYoQi2ADSkKTgpJj7ozajsGgDJ8woTnqjmIB+dxDIqImjl4pXZVEExu8UFZ2ndhmX18EBS/hdz3Lw==",
   42        "license": "OFL-1.1",
   43        "funding": {
   44          "url": "https://github.com/sponsors/ayuhito"
   45        }
   46      },
   47      "node_modules/@jridgewell/resolve-uri": {
   48        "version": "3.1.2",
   49        "resolved": "https://registry.npmjs.org/@jridgewell/resolve-uri/-/resolve-uri-3.1.2.tgz",
   50        "integrity": "sha512-bRISgCIjP20/tbWSPWMEi54QVPRZExkuD9lJL+UIxUKtwVJA8wW1Trb1jMs1RFXo1CBTNZ/5hpC9QvmKWdopKw==",
   51        "dev": true,
   52        "license": "MIT",
   53        "engines": {
   54          "node": ">=6.0.0"
   55        }
   56      },
   57      "node_modules/@jridgewell/sourcemap-codec": {
   58        "version": "1.6.0",
   59        "resolved": "https://registry.npmjs.org/@jridgewell/sourcemap-codec/-/sourcemap-codec-1.6.0.tgz",
   60        "integrity": "sha512-T7jf+5zgsZHwNJ4lvQ7/aezbyk0nNX+zJVWpmHA7VYsEx7a7qr5Rg5IbtJFqkgze5Y2sruq1RUY8Q837Od7iFw==",
   61        "dev": true,
   62        "license": "MIT"
   63      },
   64      "node_modules/@jridgewell/trace-mapping": {
   65        "version": "0.3.31",
   66        "resolved": "https://registry.npmjs.org/@jridgewell/trace-mapping/-/trace-mapping-0.3.31.tgz",
   67        "integrity": "sha512-zzNR+SdQSDJzc8joaeP8QQoCQr8NuYx2dIIytl1QeBEZHJ9uW6hebsrYgbz8hJwUQao3TWCMtmfV8Nu1twOLAw==",
   68        "dev": true,
   69        "license": "MIT",
   70        "dependencies": {
   71          "@jridgewell/resolve-uri": "^3.1.0",
   72          "@jridgewell/sourcemap-codec": "^1.4.14"
   73        }
   74      },
   75      "node_modules/@oxc-project/types": {
   76        "version": "0.152.0",
   77        "resolved": "https://registry.npmjs.org/@oxc-project/types/-/types-0.152.0.tgz",
   78        "integrity": "sha512-oM/5rLBm2tPkg0iBgkH/FOeR3PCDpY19GTgAZjMFM8h9WI9VW7cLgzp6nwtarYKmovavIQZ+Fe/RKX/8C8O/Rw==",
   79        "dev": true,
   80        "license": "MIT",
   81        "funding": {
   82          "url": "https://github.com/sponsors/oxc-project"
   83        }
   84      },
   85      "node_modules/@rolldown/binding-android-arm-eabi": {
   86        "version": "1.2.12",
   87        "resolved": "https://registry.npmjs.org/@rolldown/binding-android-arm-eabi/-/binding-android-arm-eabi-1.2.12.tgz",
   88        "integrity": "sha512-dB/a1214qKfHMXCpgqR4OZT+jS4kTyEXbQGJPqzobt5EwH5rX080pxE37alt3RzvR1bf1Yz/yGqRfrYAxuPw0A==",
   89        "cpu": [
   90          "arm"
   91        ],
   92        "dev": true,
   93        "license": "MIT",
   94        "optional": true,
   95        "os": [
   96          "android"
   97        ],
   98        "engines": {
   99          "node": "^20.19.0 || >=22.12.0"
  100        }
  101      },
  102      "node_modules/@rolldown/binding-android-arm64": {
  103        "version": "1.2.12",
  104        "resolved": "https://registry.npmjs.org/@rolldown/binding-android-arm64/-/binding-android-arm64-1.2.12.tgz",
  105        "integrity": "sha512-7KHFgQ5VJxIHcLlrwrc3Xbds7oTNQT7Pgi9gQCJKrd2VGab/UksIOYp6VD8MzCstGxOKMgNamPwUCfxPdP1OHg==",
  106        "cpu": [
  107          "arm64"
  108        ],
  109        "dev": true,
  110        "license": "MIT",
  111        "optional": true,
  112        "os": [
  113          "android"
  114        ],
  115        "engines": {
  116          "node": "^20.19.0 || >=22.12.0"
  117        }
  118      },
  119      "node_modules/@rolldown/binding-darwin-arm64": {
  120        "version": "1.2.12",
  121        "resolved": "https://registry.npmjs.org/@rolldown/binding-darwin-arm64/-/binding-darwin-arm64-1.2.12.tgz",
  122        "integrity": "sha512-3YIhqHD96nA5SaYNRBR16HnGv4oavZvXfD/ayHM+oYZ0WD/8lBAtf6zQua4kEyAvpqrluKXl0lnOBoiNby7x9w==",
  123        "cpu": [
  124          "arm64"
  125        ],
  126        "dev": true,
  127        "license": "MIT",
  128        "optional": true,
  129        "os": [
  130          "darwin"
  131        ],
  132        "engines": {
  133          "node": "^20.19.0 || >=22.12.0"
  134        }
  135      },
  136      "node_modules/@rolldown/binding-darwin-x64": {
  137        "version": "1.2.12",
  138        "resolved": "https://registry.npmjs.org/@rolldown/binding-darwin-x64/-/binding-darwin-x64-1.2.12.tgz",
  139        "integrity": "sha512-UuuJ35MFw4gmFOrE9pEqIV+K3syIKveph+Qc1/ljHZVdoDW4pz/JHR/eMVom+TZGl/5OOvGJOWaOCVt3ZfqhxA==",
  140        "cpu": [
  141          "x64"
  142        ],
  143        "dev": true,
  144        "license": "MIT",
  145        "optional": true,
  146        "os": [
  147          "darwin"
  148        ],
  149        "engines": {
  150          "node": "^20.19.0 || >=22.12.0"
  151        }
  152      },
  153      "node_modules/@rolldown/binding-freebsd-x64": {
  154        "version": "1.2.12",
  155        "resolved": "https://registry.npmjs.org/@rolldown/binding-freebsd-x64/-/binding-freebsd-x64-1.2.12.tgz",
  156        "integrity": "sha512-uMvssit0a4W+/7D8CbHUvG719mH3R2jwXAlh/XcPvuHTE0g++LymF88DCGNX0HM2rBOn0xrzgXktIB6fLSJBTQ==",
  157        "cpu": [
  158          "x64"
  159        ],
  160        "dev": true,
  161        "license": "MIT",
  162        "optional": true,
  163        "os": [
  164          "freebsd"
  165        ],
  166        "engines": {
  167          "node": "^20.19.0 || >=22.12.0"
  168        }
  169      },
  170      "node_modules/@rolldown/binding-linux-arm-gnueabihf": {
  171        "version": "1.2.12",
  172        "resolved": "https://registry.npmjs.org/@rolldown/binding-linux-arm-gnueabihf/-/binding-linux-arm-gnueabihf-1.2.12.tgz",
  173        "integrity": "sha512-XcFu0R0xWnwzSf4IQgFH1rJIckPN1pLy2R+4r9IDB7Yfu/ys9cVqfa4pBrMHj7a3gl8mIR4nRNPg0e5IvEVs6g==",
  174        "cpu": [
  175          "arm"
  176        ],
  177        "dev": true,
  178        "license": "MIT",
  179        "optional": true,
  180        "os": [
  181          "linux"
  182        ],
  183        "engines": {
  184          "node": "^20.19.0 || >=22.12.0"
  185        }
  186      },
  187      "node_modules/@rolldown/binding-linux-arm64-gnu": {
  188        "version": "1.2.12",
  189        "resolved": "https://registry.npmjs.org/@rolldown/binding-linux-arm64-gnu/-/binding-linux-arm64-gnu-1.2.12.tgz",
  190        "integrity": "sha512-260UrKgn8tz39ak+SMDOirKzr7V04M9dWPw5llW00SwBivCZoWcRBKV1d8cXnRkUmSZA3BdiUmBHWk7734Ulpw==",
  191        "cpu": [
  192          "arm64"
  193        ],
  194        "dev": true,
  195        "libc": [
  196          "glibc"
  197        ],
  198        "license": "MIT",
  199        "optional": true,
  200        "os": [
  201          "linux"
  202        ],
  203        "engines": {
  204          "node": "^20.19.0 || >=22.12.0"
  205        }
  206      },
  207      "node_modules/@rolldown/binding-linux-arm64-musl": {
  208        "version": "1.2.12",
  209        "resolved": "https://registry.npmjs.org/@rolldown/binding-linux-arm64-musl/-/binding-linux-arm64-musl-1.2.12.tgz",
  210        "integrity": "sha512-5YK1I9SqDkbPgc1IA8BgDl34suqUS2q0KWnBrirm0E51YjOs6eo6dV6jbQfNE/argHRSvd0QUGgtpIoYx+WWpw==",
  211        "cpu": [
  212          "arm64"
  213        ],
  214        "dev": true,
  215        "libc": [
  216          "musl"
  217        ],
  218        "license": "MIT",
  219        "optional": true,
  220        "os": [
  221          "linux"
  222        ],
  223        "engines": {
  224          "node": "^20.19.0 || >=22.12.0"
  225        }
  226      },
  227      "node_modules/@rolldown/binding-linux-ppc64-gnu": {
  228        "version": "1.2.12",
  229        "resolved": "https://registry.npmjs.org/@rolldown/binding-linux-ppc64-gnu/-/binding-linux-ppc64-gnu-1.2.12.tgz",
  230        "integrity": "sha512-Rkcrmp7eFRg74yL5fXEU91JEWbdEPLevWwGtXpmhbjlD1StScbWTmO94Bhly+Mo+ketKYkdmM1vNUKeWSlx8cQ==",
  231        "cpu": [
  232          "ppc64"
  233        ],
  234        "dev": true,
  235        "libc": [
  236          "glibc"
  237        ],
  238        "license": "MIT",
  239        "optional": true,
  240        "os": [
  241          "linux"
  242        ],
  243        "engines": {
  244          "node": "^20.19.0 || >=22.12.0"
  245        }
  246      },
  247      "node_modules/@rolldown/binding-linux-s390x-gnu": {
  248        "version": "1.2.12",
  249        "resolved": "https://registry.npmjs.org/@rolldown/binding-linux-s390x-gnu/-/binding-linux-s390x-gnu-1.2.12.tgz",
  250        "integrity": "sha512-qvK4DuAsQc2BSjlx+Xr+IzOIvvxbGZqxFwdWfG6F518Erj0GGISyQbJ6pIappnOxlNPzNHvo/L0BwB30GZ+zVw==",
  251        "cpu": [
  252          "s390x"
  253        ],
  254        "dev": true,
  255        "libc": [
  256          "glibc"
  257        ],
  258        "license": "MIT",
  259        "optional": true,
  260        "os": [
  261          "linux"
  262        ],
  263        "engines": {
  264          "node": "^20.19.0 || >=22.12.0"
  265        }
  266      },
  267      "node_modules/@rolldown/binding-linux-x64-gnu": {
  268        "version": "1.2.12",
  269        "resolved": "https://registry.npmjs.org/@rolldown/binding-linux-x64-gnu/-/binding-linux-x64-gnu-1.2.12.tgz",
  270        "integrity": "sha512-Q9uLBO53Xd4QIq1WOycVQyPP1O4HhraEV2qqb3uTrnVw6QZih9duY4vNXOivL1xoUS1/z+W8eF4NMfl2a8Sdjw==",
  271        "cpu": [
  272          "x64"
  273        ],
  274        "dev": true,
  275        "libc": [
  276          "glibc"
  277        ],
  278        "license": "MIT",
  279        "optional": true,
  280        "os": [
  281          "linux"
  282        ],
  283        "engines": {
  284          "node": "^20.19.0 || >=22.12.0"
  285        }
  286      },
  287      "node_modules/@rolldown/binding-linux-x64-musl": {
  288        "version": "1.2.12",
  289        "resolved": "https://registry.npmjs.org/@rolldown/binding-linux-x64-musl/-/binding-linux-x64-musl-1.2.12.tgz",
  290        "integrity": "sha512-3IBxWFMjbOZskDPKv8Lf9BCnahlKuHthWkYnyIxOH/QcJrFcS4EmcenthApkwr/5+nEqZlLzeYbxeMaX7A5u4g==",
  291        "cpu": [
  292          "x64"
  293        ],
  294        "dev": true,
  295        "libc": [
  296          "musl"
  297        ],
  298        "license": "MIT",
  299        "optional": true,
  300        "os": [
  301          "linux"
  302        ],
  303        "engines": {
  304          "node": "^20.19.0 || >=22.12.0"
  305        }
  306      },
  307      "node_modules/@rolldown/binding-openharmony-arm64": {
  308        "version": "1.2.12",
  309        "resolved": "https://registry.npmjs.org/@rolldown/binding-openharmony-arm64/-/binding-openharmony-arm64-1.2.12.tgz",
  310        "integrity": "sha512-xtX61xg4LKPkPWilZU1ynKClz5Gj4bf74LML4r3eVLWumKnGjoEr1OSHQhMdbBDoYTi+yjrujvpZe2pUnqCrrA==",
  311        "cpu": [
  312          "arm64"
  313        ],
  314        "dev": true,
  315        "license": "MIT",
  316        "optional": true,
  317        "os": [
  318          "openharmony"
  319        ],
  320        "engines": {
  321          "node": "^20.19.0 || >=22.12.0"
  322        }
  323      },
  324      "node_modules/@rolldown/binding-win32-arm64-msvc": {
  325        "version": "1.2.12",
  326        "resolved": "https://registry.npmjs.org/@rolldown/binding-win32-arm64-msvc/-/binding-win32-arm64-msvc-1.2.12.tgz",
  327        "integrity": "sha512-At7fPB6PCaIjzgIhEZFxuT+BBFqiQibJDT4d3PhiR3f4E7bbMZF4aKblbFfEM3sETRDd1YiQx/+U/g/B/ou5Ew==",
  328        "cpu": [
  329          "arm64"
  330        ],
  331        "dev": true,
  332        "license": "MIT",
  333        "optional": true,
  334        "os": [
  335          "win32"
  336        ],
  337        "engines": {
  338          "node": "^20.19.0 || >=22.12.0"
  339        }
  340      },
  341      "node_modules/@rolldown/binding-win32-x64-msvc": {
  342        "version": "1.2.12",
  343        "resolved": "https://registry.npmjs.org/@rolldown/binding-win32-x64-msvc/-/binding-win32-x64-msvc-1.2.12.tgz",
  344        "integrity": "sha512-WIw2haVKwjuYdXkHaoC0mF8Le71TuCBxjrdKqLbJGctbBABj+ClfmNvtbOnzpq3RokNo5+V1qhtSzJyXorsklQ==",
  345        "cpu": [
  346          "x64"
  347        ],
  348        "dev": true,
  349        "license": "MIT",
  350        "optional": true,
  351        "os": [
  352          "win32"
  353        ],
  354        "engines": {
  355          "node": "^20.19.0 || >=22.12.0"
  356        }
  357      },
  358      "node_modules/@rolldown/pluginutils": {
  359        "version": "1.0.1",
  360        "resolved": "https://registry.npmjs.org/@rolldown/pluginutils/-/pluginutils-1.0.1.tgz",
  361        "integrity": "sha512-2j9bGt5Jh8hj+vPtgzPtl72j0yRxHAyumoo6TNfAjsLB04UtpSvPbPcDcBMxz7n+9CYB0c1GxQFxYRg2jimqGw==",
  362        "dev": true,
  363        "license": "MIT"
  364      },
  365      "node_modules/@types/chai": {
  366        "version": "5.2.3",
  367        "resolved": "https://registry.npmjs.org/@types/chai/-/chai-5.2.3.tgz",
  368        "integrity": "sha512-Mw558oeA9fFbv65/y4mHtXDs9bPnFMZAL/jxdPFUpOHHIXX91mcgEHbS5Lahr+pwZFR8A7GQleRWeI6cGFC2UA==",
  369        "dev": true,
  370        "license": "MIT",
  371        "dependencies": {
  372          "@types/deep-eql": "*",
  373          "assertion-error": "^2.0.1"
  374        }
  375      },
  376      "node_modules/@types/deep-eql": {
  377        "version": "4.0.2",
  378        "resolved": "https://registry.npmjs.org/@types/deep-eql/-/deep-eql-4.0.2.tgz",
  379        "integrity": "sha512-c9h9dVVMigMPc4bwTvC5dxqtqJZwQPePsWjPlpSOnojbor6pGqdk541lfA7AqFQr5pB1BRdq0juY9db81BwyFw==",
  380        "dev": true,
  381        "license": "MIT"
  382      },
  383      "node_modules/@types/estree": {
  384        "version": "1.0.9",
  385        "resolved": "https://registry.npmjs.org/@types/estree/-/estree-1.0.9.tgz",
  386        "integrity": "sha512-GhdPgy1el4/ImP05X05Uw4cw2/M93BCUmnEvWZNStlCzEKME4Fkk+YpoA5OiHNQmoS7Cafb8Xa3Pya8m1Qrzeg==",
  387        "dev": true,
  388        "license": "MIT"
  389      },
  390      "node_modules/@types/node": {
  391        "version": "22.20.5",
  392        "resolved": "https://registry.npmjs.org/@types/node/-/node-22.20.5.tgz",
  393        "integrity": "sha512-U2+DNr+wSjpsTS/wZGYHq7GcwfuSmKiKvoPvK22zwTlRhU91yOniN4qRR5KhIjvif7ysw/dz/hKmfDH0Ris4aA==",
  394        "dev": true,
  395        "license": "MIT",
  396        "dependencies": {
  397          "undici-types": "~6.21.0"
  398        }
  399      },
  400      "node_modules/@types/react": {
  401        "version": "19.3.0",
  402        "resolved": "https://registry.npmjs.org/@types/react/-/react-19.3.0.tgz",
  403        "integrity": "sha512-N0rFCuH9YoxG9/m61l9MfpJKfmLOVU0em7ipIz6TRgSSkvReLB9vL85GB+yr8Bs5leqpvg96JSwF4ZS1s4viQg==",
  404        "devOptional": true,
  405        "license": "MIT",
  406        "dependencies": {
  407          "csstype": "^3.2.2"
  408        }
  409      },
  410      "node_modules/@types/react-dom": {
  411        "version": "19.3.0",
  412        "resolved": "https://registry.npmjs.org/@types/react-dom/-/react-dom-19.3.0.tgz",
  413        "integrity": "sha512-ZI7bU42mZXXKHn/qNLEw2IrbiINU7X5+vfgdixBHkCNpYWXjKgfQ/P+uyGb5CjOLB9UcnTeg3rylQtV2hym44Q==",
  414        "dev": true,
  415        "license": "MIT",
  416        "peerDependencies": {
  417          "@types/react": "^19.3.0"
  418        }
  419      },
  420      "node_modules/@vitejs/plugin-react": {
  421        "version": "6.1.1",
  422        "resolved": "https://registry.npmjs.org/@vitejs/plugin-react/-/plugin-react-6.1.1.tgz",
  423        "integrity": "sha512-yxLaQV9gkhS8ezJqCM6+ndU7mDY6gqAg75NQ+0IjwEI8IYOmQCgkRwHKVSfWXW076DsqMo0Dk+0FK1U+M5RgFw==",
  424        "dev": true,
  425        "license": "MIT",
  426        "dependencies": {
  427          "@rolldown/pluginutils": "^1.0.1"
  428        },
  429        "engines": {
  430          "node": "^20.19.0 || >=22.12.0"
  431        },
  432        "peerDependencies": {
  433          "@rolldown/plugin-babel": "^0.1.7 || ^0.2.0",
  434          "babel-plugin-react-compiler": "^1.0.0",
  435          "oxc-transform-react": "^0.145.0",
  436          "vite": "^8.0.0"
  437        },
  438        "peerDependenciesMeta": {
  439          "@rolldown/plugin-babel": {
  440            "optional": true
  441          },
  442          "babel-plugin-react-compiler": {
  443            "optional": true
  444          },
  445          "oxc-transform-react": {
  446            "optional": true
  447          }
  448        }
  449      },
  450      "node_modules/@vitest/mocker": {
  451        "version": "5.0.3",
  452        "resolved": "https://registry.npmjs.org/@vitest/mocker/-/mocker-5.0.3.tgz",
  453        "integrity": "sha512-T8sWAIbkSyAjkwTcaEc3Iu0o9A27X1/kdXrizhZkGuSKScRQtRzclfAMpOTcGdXCsqxeWlpGy3XjqaW8CpLORg==",
  454        "dev": true,
  455        "license": "MIT",
  456        "dependencies": {
  457          "@jridgewell/trace-mapping": "0.3.31",
  458          "@vitest/spy": "5.0.3",
  459          "estree-walker": "^3.0.3",
  460          "magic-string": "^1.2.3"
  461        },
  462        "funding": {
  463          "url": "https://opencollective.com/vitest"
  464        },
  465        "peerDependencies": {
  466          "msw": "^2.4.9",
  467          "vite": "^6.0.0 || ^7.0.0 || ^8.0.0"
  468        },
  469        "peerDependenciesMeta": {
  470          "msw": {
  471            "optional": true
  472          },
  473          "vite": {
  474            "optional": true
  475          }
  476        }
  477      },
  478      "node_modules/@vitest/spy": {
  479        "version": "5.0.3",
  480        "resolved": "https://registry.npmjs.org/@vitest/spy/-/spy-5.0.3.tgz",
  481        "integrity": "sha512-XhFysQTB8AZ+P4gMi+Lpo99vg2AZi0qKpaB9yXQl37+CaMEAPO3iH/wGVnSyL5MPERiLezpqTVtrR6UZH5GCXg==",
  482        "dev": true,
  483        "license": "MIT",
  484        "funding": {
  485          "url": "https://opencollective.com/vitest"
  486        }
  487      },
  488      "node_modules/assertion-error": {
  489        "version": "2.0.1",
  490        "resolved": "https://registry.npmjs.org/assertion-error/-/assertion-error-2.0.1.tgz",
  491        "integrity": "sha512-Izi8RQcffqCeNVgFigKli1ssklIbpHnCYc6AknXGYoB6grJqyeby7jv12JUQgmTAnIDnbck1uxksT4dzN3PWBA==",
  492        "dev": true,
  493        "license": "MIT",
  494        "engines": {
  495          "node": ">=12"
  496        }
  497      },
  498      "node_modules/chai": {
  499        "version": "6.3.0",
  500        "resolved": "https://registry.npmjs.org/chai/-/chai-6.3.0.tgz",
  501        "integrity": "sha512-XWAtwJ6OHO+tj0EKCs0Y2UamnyOxseZWltU4x2U2wh8g4AigdjwvtUjvLP2tqkA/avxHEtzxNaqGq/YGNwckKg==",
  502        "dev": true,
  503        "license": "MIT",
  504        "engines": {
  505          "node": ">=18"
  506        }
  507      },
  508      "node_modules/cookie": {
  509        "version": "1.1.1",
  510        "resolved": "https://registry.npmjs.org/cookie/-/cookie-1.1.1.tgz",
  511        "integrity": "sha512-ei8Aos7ja0weRpFzJnEA9UHJ/7XQmqglbRwnf2ATjcB9Wq874VKH9kfjjirM6UhU2/E5fFYadylyhFldcqSidQ==",
  512        "license": "MIT",
  513        "engines": {
  514          "node": ">=18"
  515        },
  516        "funding": {
  517          "type": "opencollective",
  518          "url": "https://opencollective.com/express"
  519        }
  520      },
  521      "node_modules/csstype": {
  522        "version": "3.2.3",
  523        "resolved": "https://registry.npmjs.org/csstype/-/csstype-3.2.3.tgz",
  524        "integrity": "sha512-z1HGKcYy2xA8AGQfwrn0PAy+PB7X/GSj3UVJW9qKyn43xWa+gl5nXmU4qqLMRzWVLFC8KusUX8T/0kCiOYpAIQ==",
  525        "devOptional": true,
  526        "license": "MIT"
  527      },
  528      "node_modules/detect-libc": {
  529        "version": "2.1.2",
  530        "resolved": "https://registry.npmjs.org/detect-libc/-/detect-libc-2.1.2.tgz",
  531        "integrity": "sha512-Btj2BOOO83o3WyH59e8MgXsxEQVcarkUOpEYrubB0urwnN10yQ364rsiByU11nZlqWYZm05i/of7io4mzihBtQ==",
  532        "dev": true,
  533        "license": "Apache-2.0",
  534        "engines": {
  535          "node": ">=8"
  536        }
  537      },
  538      "node_modules/es-module-lexer": {
  539        "version": "2.3.2",
  540        "resolved": "https://registry.npmjs.org/es-module-lexer/-/es-module-lexer-2.3.2.tgz",
  541        "integrity": "sha512-poHGpORABojJJucnV9KbOavETW8lBVnphkW77ER5/BQ5Fz7oXSoCNek7IH3vR5nRjdsEz926ibFYX8KtLQmdyw==",
  542        "dev": true,
  543        "license": "MIT"
  544      },
  545      "node_modules/estree-walker": {
  546        "version": "3.0.3",
  547        "resolved": "https://registry.npmjs.org/estree-walker/-/estree-walker-3.0.3.tgz",
  548        "integrity": "sha512-7RUKfXgSMMkzt6ZuXmqapOurLGPPfgj6l9uRZ7lRGolvk0y2yocc35LdcxKC5PQZdn2DMqioAQ2NoWcrTKmm6g==",
  549        "dev": true,
  550        "license": "MIT",
  551        "dependencies": {
  552          "@types/estree": "^1.0.0"
  553        }
  554      },
  555      "node_modules/expect-type": {
  556        "version": "1.4.0",
  557        "resolved": "https://registry.npmjs.org/expect-type/-/expect-type-1.4.0.tgz",
  558        "integrity": "sha512-KfYbmpRm0VbLjEvVa9yGwCi9GI34xvi7A/HXYWQO65CSD2u3MczUJSuwXKFIxlGsgBQizV9q5J9NHj4VG0n+pA==",
  559        "dev": true,
  560        "license": "Apache-2.0",
  561        "engines": {
  562          "node": ">=12.0.0"
  563        }
  564      },
  565      "node_modules/fdir": {
  566        "version": "6.5.0",
  567        "resolved": "https://registry.npmjs.org/fdir/-/fdir-6.5.0.tgz",
  568        "integrity": "sha512-tIbYtZbucOs0BRGqPJkshJUYdL+SDH7dVM8gjy+ERp3WAUjLEFJE+02kanyHtwjWOnwrKYBiwAmM0p4kLJAnXg==",
  569        "dev": true,
  570        "license": "MIT",
  571        "engines": {
  572          "node": ">=12.0.0"
  573        },
  574        "peerDependencies": {
  575          "picomatch": "^3 || ^4"
  576        },
  577        "peerDependenciesMeta": {
  578          "picomatch": {
  579            "optional": true
  580          }
  581        }
  582      },
  583      "node_modules/fsevents": {
  584        "version": "2.3.3",
  585        "resolved": "https://registry.npmjs.org/fsevents/-/fsevents-2.3.3.tgz",
  586        "integrity": "sha512-5xoDfX+fL7faATnagmWPpbFtwh/R77WmMMqqHGS65C3vvB0YHrgF+B1YmZ3441tMj5n63k0212XNoJwzlhffQw==",
  587        "dev": true,
  588        "hasInstallScript": true,
  589        "license": "MIT",
  590        "optional": true,
  591        "os": [
  592          "darwin"
  593        ],
  594        "engines": {
  595          "node": "^8.16.0 || ^10.6.0 || >=11.0.0"
  596        }
  597      },
  598      "node_modules/lightningcss": {
  599        "version": "1.33.0",
  600        "resolved": "https://registry.npmjs.org/lightningcss/-/lightningcss-1.33.0.tgz",
  601        "integrity": "sha512-WkUDrojuJs0xkgGf2udWxa3yGBRxPtxUkB79i6aCZLRgc7PM8fZe9TosfPDcvEpQZbuFASnHYmRLBLUbmLOIIA==",
  602        "dev": true,
  603        "license": "MPL-2.0",
  604        "dependencies": {
  605          "detect-libc": "^2.0.3"
  606        },
  607        "engines": {
  608          "node": ">= 12.0.0"
  609        },
  610        "funding": {
  611          "type": "opencollective",
  612          "url": "https://opencollective.com/parcel"
  613        },
  614        "optionalDependencies": {
  615          "lightningcss-android-arm64": "1.33.0",
  616          "lightningcss-darwin-arm64": "1.33.0",
  617          "lightningcss-darwin-x64": "1.33.0",
  618          "lightningcss-freebsd-x64": "1.33.0",
  619          "lightningcss-linux-arm-gnueabihf": "1.33.0",
  620          "lightningcss-linux-arm64-gnu": "1.33.0",
  621          "lightningcss-linux-arm64-musl": "1.33.0",
  622          "lightningcss-linux-x64-gnu": "1.33.0",
  623          "lightningcss-linux-x64-musl": "1.33.0",
  624          "lightningcss-win32-arm64-msvc": "1.33.0",
  625          "lightningcss-win32-x64-msvc": "1.33.0"
  626        }
  627      },
  628      "node_modules/lightningcss-android-arm64": {
  629        "version": "1.33.0",
  630        "resolved": "https://registry.npmjs.org/lightningcss-android-arm64/-/lightningcss-android-arm64-1.33.0.tgz",
  631        "integrity": "sha512-gEpRTalKdosp4Bb8qWtc2iOgE5SeIHlpS1up9bFq2wAyYhl1UdTObYiHe98zEM9SQvSoqQZ1IQD0JNpg3Ml5pg==",
  632        "cpu": [
  633          "arm64"
  634        ],
  635        "dev": true,
  636        "license": "MPL-2.0",
  637        "optional": true,
  638        "os": [
  639          "android"
  640        ],
  641        "engines": {
  642          "node": ">= 12.0.0"
  643        },
  644        "funding": {
  645          "type": "opencollective",
  646          "url": "https://opencollective.com/parcel"
  647        }
  648      },
  649      "node_modules/lightningcss-darwin-arm64": {
  650        "version": "1.33.0",
  651        "resolved": "https://registry.npmjs.org/lightningcss-darwin-arm64/-/lightningcss-darwin-arm64-1.33.0.tgz",
  652        "integrity": "sha512-Sciaz8eenNTKn9b3t7+xr0ipTp9YxKQY4npwQ3mrRuL0BAVHBLyZxofhaKBAVtzmtRZ/zTyo0/to4B1uWG/Djg==",
  653        "cpu": [
  654          "arm64"
  655        ],
  656        "dev": true,
  657        "license": "MPL-2.0",
  658        "optional": true,
  659        "os": [
  660          "darwin"
  661        ],
  662        "engines": {
  663          "node": ">= 12.0.0"
  664        },
  665        "funding": {
  666          "type": "opencollective",
  667          "url": "https://opencollective.com/parcel"
  668        }
  669      },
  670      "node_modules/lightningcss-darwin-x64": {
  671        "version": "1.33.0",
  672        "resolved": "https://registry.npmjs.org/lightningcss-darwin-x64/-/lightningcss-darwin-x64-1.33.0.tgz",
  673        "integrity": "sha512-Z5UPAxzrjlWNNyGy6i65cJzzvgJ5D3T6wMvs+gWpY9d7qRhANrxqAp6LhxIgZhWEw18RfJTGcRxjuLIBr+m8XQ==",
  674        "cpu": [
  675          "x64"
  676        ],
  677        "dev": true,
  678        "license": "MPL-2.0",
  679        "optional": true,
  680        "os": [
  681          "darwin"
  682        ],
  683        "engines": {
  684          "node": ">= 12.0.0"
  685        },
  686        "funding": {
  687          "type": "opencollective",
  688          "url": "https://opencollective.com/parcel"
  689        }
  690      },
  691      "node_modules/lightningcss-freebsd-x64": {
  692        "version": "1.33.0",
  693        "resolved": "https://registry.npmjs.org/lightningcss-freebsd-x64/-/lightningcss-freebsd-x64-1.33.0.tgz",
  694        "integrity": "sha512-QQM/Ti/hQajJwCY+RiWuCZ9sdtI/XQk7nDK5vC8kkdwixezOlDgvDx7+RT+QjK6FcFT4MpsuoBnHIo/O3StRRg==",
  695        "cpu": [
  696          "x64"
  697        ],
  698        "dev": true,
  699        "license": "MPL-2.0",
  700        "optional": true,
  701        "os": [
  702          "freebsd"
  703        ],
  704        "engines": {
  705          "node": ">= 12.0.0"
  706        },
  707        "funding": {
  708          "type": "opencollective",
  709          "url": "https://opencollective.com/parcel"
  710        }
  711      },
  712      "node_modules/lightningcss-linux-arm-gnueabihf": {
  713        "version": "1.33.0",
  714        "resolved": "https://registry.npmjs.org/lightningcss-linux-arm-gnueabihf/-/lightningcss-linux-arm-gnueabihf-1.33.0.tgz",
  715        "integrity": "sha512-N7FVBe6iS24MlM6R/4RBTxGhQheZGs7tiQ9U32UtF75NzP5Q7xWPRqLBCKxlRQRk3rY1jCIPLzx7WzOhuUIRLQ==",
  716        "cpu": [
  717          "arm"
  718        ],
  719        "dev": true,
  720        "license": "MPL-2.0",
  721        "optional": true,
  722        "os": [
  723          "linux"
  724        ],
  725        "engines": {
  726          "node": ">= 12.0.0"
  727        },
  728        "funding": {
  729          "type": "opencollective",
  730          "url": "https://opencollective.com/parcel"
  731        }
  732      },
  733      "node_modules/lightningcss-linux-arm64-gnu": {
  734        "version": "1.33.0",
  735        "resolved": "https://registry.npmjs.org/lightningcss-linux-arm64-gnu/-/lightningcss-linux-arm64-gnu-1.33.0.tgz",
  736        "integrity": "sha512-j2v/itmy4HlNxlc6voKXYgBqNi0Ng2LShg4z7GufpEgs05P+2suBVyi9I6YHq5uoVFx9ETin3eCEhLVyXGQnKg==",
  737        "cpu": [
  738          "arm64"
  739        ],
  740        "dev": true,
  741        "libc": [
  742          "glibc"
  743        ],
  744        "license": "MPL-2.0",
  745        "optional": true,
  746        "os": [
  747          "linux"
  748        ],
  749        "engines": {
  750          "node": ">= 12.0.0"
  751        },
  752        "funding": {
  753          "type": "opencollective",
  754          "url": "https://opencollective.com/parcel"
  755        }
  756      },
  757      "node_modules/lightningcss-linux-arm64-musl": {
  758        "version": "1.33.0",
  759        "resolved": "https://registry.npmjs.org/lightningcss-linux-arm64-musl/-/lightningcss-linux-arm64-musl-1.33.0.tgz",
  760        "integrity": "sha512-yiO5ROMuYQgXbC60yjZU5CYSFZGKXL0HFATXt9mHJn1+zW55oCtMI9NfcVhYLMFDL7gV7oBPon/EmMMGg2OvtQ==",
  761        "cpu": [
  762          "arm64"
  763        ],
  764        "dev": true,
  765        "libc": [
  766          "musl"
  767        ],
  768        "license": "MPL-2.0",
  769        "optional": true,
  770        "os": [
  771          "linux"
  772        ],
  773        "engines": {
  774          "node": ">= 12.0.0"
  775        },
  776        "funding": {
  777          "type": "opencollective",
  778          "url": "https://opencollective.com/parcel"
  779        }
  780      },
  781      "node_modules/lightningcss-linux-x64-gnu": {
  782        "version": "1.33.0",
  783        "resolved": "https://registry.npmjs.org/lightningcss-linux-x64-gnu/-/lightningcss-linux-x64-gnu-1.33.0.tgz",
  784        "integrity": "sha512-ar+Ju7LmcN0Jo4FpL4hpFybwNG9/3A/Br5KW2n2jyODg3MEZXaDYADdemoNS+BDNfMgKvylJLj4S5tyRActuAg==",
  785        "cpu": [
  786          "x64"
  787        ],
  788        "dev": true,
  789        "libc": [
  790          "glibc"
  791        ],
  792        "license": "MPL-2.0",
  793        "optional": true,
  794        "os": [
  795          "linux"
  796        ],
  797        "engines": {
  798          "node": ">= 12.0.0"
  799        },
  800        "funding": {
  801          "type": "opencollective",
  802          "url": "https://opencollective.com/parcel"
  803        }
  804      },
  805      "node_modules/lightningcss-linux-x64-musl": {
  806        "version": "1.33.0",
  807        "resolved": "https://registry.npmjs.org/lightningcss-linux-x64-musl/-/lightningcss-linux-x64-musl-1.33.0.tgz",
  808        "integrity": "sha512-RYiYbkokw0trfKqqzfF55lginwEPrD3OJDfTuJzFs1MK6iFnDenaz1fqLLtX4ITG3OktJQXOeTaw1awrBAlZPw==",
  809        "cpu": [
  810          "x64"
  811        ],
  812        "dev": true,
  813        "libc": [
  814          "musl"
  815        ],
  816        "license": "MPL-2.0",
  817        "optional": true,
  818        "os": [
  819          "linux"
  820        ],
  821        "engines": {
  822          "node": ">= 12.0.0"
  823        },
  824        "funding": {
  825          "type": "opencollective",
  826          "url": "https://opencollective.com/parcel"
  827        }
  828      },
  829      "node_modules/lightningcss-win32-arm64-msvc": {
  830        "version": "1.33.0",
  831        "resolved": "https://registry.npmjs.org/lightningcss-win32-arm64-msvc/-/lightningcss-win32-arm64-msvc-1.33.0.tgz",
  832        "integrity": "sha512-1K+MPfLSFVpphzpdbfkhlWk6wBrTObBzS2T6db10PNOZgR9GoVsAWzwNyuhUYYbTp23j+4RrncfujZ4uAzXvwA==",
  833        "cpu": [
  834          "arm64"
  835        ],
  836        "dev": true,
  837        "license": "MPL-2.0",
  838        "optional": true,
  839        "os": [
  840          "win32"
  841        ],
  842        "engines": {
  843          "node": ">= 12.0.0"
  844        },
  845        "funding": {
  846          "type": "opencollective",
  847          "url": "https://opencollective.com/parcel"
  848        }
  849      },
  850      "node_modules/lightningcss-win32-x64-msvc": {
  851        "version": "1.33.0",
  852        "resolved": "https://registry.npmjs.org/lightningcss-win32-x64-msvc/-/lightningcss-win32-x64-msvc-1.33.0.tgz",
  853        "integrity": "sha512-OlEICDx/Xl0FqSp4bry8zFnCvGpig3Gl4gCquvYwHuqJKEC1+n9NgDniFvqHGmMv1ZkqDJrDqKKSykTDX+ehuA==",
  854        "cpu": [
  855          "x64"
  856        ],
  857        "dev": true,
  858        "license": "MPL-2.0",
  859        "optional": true,
  860        "os": [
  861          "win32"
  862        ],
  863        "engines": {
  864          "node": ">= 12.0.0"
  865        },
  866        "funding": {
  867          "type": "opencollective",
  868          "url": "https://opencollective.com/parcel"
  869        }
  870      },
  871      "node_modules/lucide-react": {
  872        "version": "1.50.0",
  873        "resolved": "https://registry.npmjs.org/lucide-react/-/lucide-react-1.50.0.tgz",
  874        "integrity": "sha512-RqHPQtKX6S9IE1xOL4oTHHsVQbcwJWTnmlxI6AdI9IpOwKiy7q+COPCQyMepI/Qu1x3h7sunpyEMvqtgFbgNiQ==",
  875        "license": "ISC",
  876        "peerDependencies": {
  877          "@types/react": "*",
  878          "react": "^16.5.1 || ^17.0.0 || ^18.0.0 || ^19.0.0"
  879        },
  880        "peerDependenciesMeta": {
  881          "@types/react": {
  882            "optional": true
  883          }
  884        }
  885      },
  886      "node_modules/magic-string": {
  887        "version": "1.4.2",
  888        "resolved": "https://registry.npmjs.org/magic-string/-/magic-string-1.4.2.tgz",
  889        "integrity": "sha512-vG+rjFRj1PqdIBozIxAGMjPlOhaVe+GXpbttY/iSK7rGcJRMlwNJO7dcUwmUqkymsFLJiNGI06t4D7Fr7yRC9g==",
  890        "dev": true,
  891        "license": "MIT",
  892        "dependencies": {
  893          "@jridgewell/sourcemap-codec": "^1.6.0"
  894        }
  895      },
  896      "node_modules/nanoid": {
  897        "version": "3.3.19",
  898        "resolved": "https://registry.npmjs.org/nanoid/-/nanoid-3.3.19.tgz",
  899        "integrity": "sha512-Y2tUNy4ouw6tq5oDSKeQYGOyhkUBhNOcGV/02KC+6kd9eDGqdZd++mjMiIDilrBYvjEnCYvVtsuHCuP+okSfug==",
  900        "dev": true,
  901        "funding": [
  902          {
  903            "type": "github",
  904            "url": "https://github.com/sponsors/ai"
  905          }
  906        ],
  907        "license": "MIT",
  908        "bin": {
  909          "nanoid": "bin/nanoid.cjs"
  910        },
  911        "engines": {
  912          "node": "^10 || ^12 || ^13.7 || ^14 || >=15.0.1"
  913        }
  914      },
  915      "node_modules/obug": {
  916        "version": "2.2.1",
  917        "resolved": "https://registry.npmjs.org/obug/-/obug-2.2.1.tgz",
  918        "integrity": "sha512-XrsrhT5sybtKI6wakr2SPOlGZWWYbUXZ7a0jT8/QOeAPau+1X/bSegNe5YR75oJmEZQbKningirmGOEJCIk61Q==",
  919        "dev": true,
  920        "funding": [
  921          "https://github.com/sponsors/sxzz",
  922          "https://opencollective.com/debug"
  923        ],
  924        "license": "MIT",
  925        "engines": {
  926          "node": ">=12.20.0"
  927        }
  928      },
  929      "node_modules/picocolors": {
  930        "version": "1.1.1",
  931        "resolved": "https://registry.npmjs.org/picocolors/-/picocolors-1.1.1.tgz",
  932        "integrity": "sha512-xceH2snhtb5M9liqDsmEw56le376mTZkEX/jEb/RxNFyegNul7eNslCXP9FDj/Lcu0X8KEyMceP2ntpaHrDEVA==",
  933        "dev": true,
  934        "license": "ISC"
  935      },
  936      "node_modules/picomatch": {
  937        "version": "4.0.7",
  938        "resolved": "https://registry.npmjs.org/picomatch/-/picomatch-4.0.7.tgz",
  939        "integrity": "sha512-qcJu88Q2IWqJsDD529JKMdwGm/dvInW4HvQnRwiH9JtihJvzGOscDtHE3x1pBKeUOTysQ8kVmLnJ2kJu7yhcGA==",
  940        "dev": true,
  941        "license": "MIT",
  942        "engines": {
  943          "node": ">=12"
  944        },
  945        "funding": {
  946          "url": "https://github.com/sponsors/jonschlinkert"
  947        }
  948      },
  949      "node_modules/postcss": {
  950        "version": "8.5.28",
  951        "resolved": "https://registry.npmjs.org/postcss/-/postcss-8.5.28.tgz",
  952        "integrity": "sha512-RRuzqDtt5Y9h3quz5hWhK+TPnsmVs6WwSU6LkJMeY4HstUEDuYTG8UJSdawMRzmzAtV+KEoG8N3Qg2qLy5vM/A==",
  953        "dev": true,
  954        "funding": [
  955          {
  956            "type": "opencollective",
  957            "url": "https://opencollective.com/postcss/"
  958          },
  959          {
  960            "type": "tidelift",
  961            "url": "https://tidelift.com/funding/github/npm/postcss"
  962          },
  963          {
  964            "type": "github",
  965            "url": "https://github.com/sponsors/ai"
  966          }
  967        ],
  968        "license": "MIT",
  969        "dependencies": {
  970          "nanoid": "^3.3.18",
  971          "picocolors": "^1.1.1",
  972          "source-map-js": "^1.2.1"
  973        },
  974        "engines": {
  975          "node": "^10 || ^12 || >=14"
  976        }
  977      },
  978      "node_modules/react": {
  979        "version": "19.3.0",
  980        "resolved": "https://registry.npmjs.org/react/-/react-19.3.0.tgz",
  981        "integrity": "sha512-E8LUcbtBWt20bbl2YoHfx4ZDBdxVTfOKtCZn9cDSJ4l6/nuoApcpIBcj47t2wZoVX8g2ZHuMHbiShgCR1T5Sog==",
  982        "license": "MIT",
  983        "engines": {
  984          "node": ">=0.10.0"
  985        }
  986      },
  987      "node_modules/react-dom": {
  988        "version": "19.3.0",
  989        "resolved": "https://registry.npmjs.org/react-dom/-/react-dom-19.3.0.tgz",
  990        "integrity": "sha512-JDk8dgif51OjFoDE70+OT9ICyYr+69HlmihNwp1+Nsfbna3t5sIiCa9ZJktDmQ4/1b/rn26hIAR2uYXDMr5r0Q==",
  991        "license": "MIT",
  992        "dependencies": {
  993          "scheduler": "^0.28.0"
  994        },
  995        "peerDependencies": {
  996          "react": "^19.3.0"
  997        }
  998      },
  999      "node_modules/react-router": {
 1000        "version": "7.18.4",
 1001        "resolved": "https://registry.npmjs.org/react-router/-/react-router-7.18.4.tgz",
 1002        "integrity": "sha512-PUPQcMhMGRAslLcvtlPz/kmzBEWPhLdgLFrL7pLNepBL6dX0lWj4WD2cUYVgYCuT3jxvghYFg81cDTj44DhetQ==",
 1003        "license": "MIT",
 1004        "dependencies": {
 1005          "cookie": "^1.0.1",
 1006          "set-cookie-parser": "^2.6.0"
 1007        },
 1008        "engines": {
 1009          "node": ">=20.0.0"
 1010        },
 1011        "peerDependencies": {
 1012          "react": ">=18",
 1013          "react-dom": ">=18"
 1014        },
 1015        "peerDependenciesMeta": {
 1016          "react-dom": {
 1017            "optional": true
 1018          }
 1019        }
 1020      },
 1021      "node_modules/react-router-dom": {
 1022        "version": "7.18.4",
 1023        "resolved": "https://registry.npmjs.org/react-router-dom/-/react-router-dom-7.18.4.tgz",
 1024        "integrity": "sha512-yrfmJHIpDG7taCpqKjT1G5B6q3O2K+RN8/fgNf0lTjCwiPbQ0ei6vXX9ZjQR+7ld8Tr7Z5xmyMnZ8YJrphWQUw==",
 1025        "license": "MIT",
 1026        "dependencies": {
 1027          "react-router": "7.18.4"
 1028        },
 1029        "engines": {
 1030          "node": ">=20.0.0"
 1031        },
 1032        "peerDependencies": {
 1033          "react": ">=18",
 1034          "react-dom": ">=18"
 1035        }
 1036      },
 1037      "node_modules/rolldown": {
 1038        "version": "1.2.12",
 1039        "resolved": "https://registry.npmjs.org/rolldown/-/rolldown-1.2.12.tgz",
 1040        "integrity": "sha512-8wafseiaG80xmXSfqidUNqZcylTlhmPZZt+za2m+js2sFZ8dTNlhIOV2WcbIPx2hgwPBJpEUGFAMZ9bgBBLTSQ==",
 1041        "dev": true,
 1042        "license": "MIT",
 1043        "dependencies": {
 1044          "@oxc-project/types": "=0.152.0",
 1045          "@rolldown/pluginutils": "^1.0.0"
 1046        },
 1047        "bin": {
 1048          "rolldown": "bin/cli.mjs"
 1049        },
 1050        "engines": {
 1051          "node": "^20.19.0 || >=22.12.0"
 1052        },
 1053        "optionalDependencies": {
 1054          "@rolldown/binding-android-arm-eabi": "1.2.12",
 1055          "@rolldown/binding-android-arm64": "1.2.12",
 1056          "@rolldown/binding-darwin-arm64": "1.2.12",
 1057          "@rolldown/binding-darwin-x64": "1.2.12",
 1058          "@rolldown/binding-freebsd-x64": "1.2.12",
 1059          "@rolldown/binding-linux-arm-gnueabihf": "1.2.12",
 1060          "@rolldown/binding-linux-arm64-gnu": "1.2.12",
 1061          "@rolldown/binding-linux-arm64-musl": "1.2.12",
 1062          "@rolldown/binding-linux-ppc64-gnu": "1.2.12",
 1063          "@rolldown/binding-linux-s390x-gnu": "1.2.12",
 1064          "@rolldown/binding-linux-x64-gnu": "1.2.12",
 1065          "@rolldown/binding-linux-x64-musl": "1.2.12",
 1066          "@rolldown/binding-openharmony-arm64": "1.2.12",
 1067          "@rolldown/binding-win32-arm64-msvc": "1.2.12",
 1068          "@rolldown/binding-win32-x64-msvc": "1.2.12"
 1069        }
 1070      },
 1071      "node_modules/scheduler": {
 1072        "version": "0.28.0",
 1073        "resolved": "https://registry.npmjs.org/scheduler/-/scheduler-0.28.0.tgz",
 1074        "integrity": "sha512-juorfCmIkIw8tT+p5BXSm6PJjQF/ycEYmKyzURCIt/RaZIhL+PulbQ9Yu2z1HdOJDdqDTlxA1+xKBmHXJsczAw==",
 1075        "license": "MIT"
 1076      },
 1077      "node_modules/set-cookie-parser": {
 1078        "version": "2.7.2",
 1079        "resolved": "https://registry.npmjs.org/set-cookie-parser/-/set-cookie-parser-2.7.2.tgz",
 1080        "integrity": "sha512-oeM1lpU/UvhTxw+g3cIfxXHyJRc/uidd3yK1P242gzHds0udQBYzs3y8j4gCCW+ZJ7ad0yctld8RYO+bdurlvw==",
 1081        "license": "MIT"
 1082      },
 1083      "node_modules/source-map-js": {
 1084        "version": "1.2.2",
 1085        "resolved": "https://registry.npmjs.org/source-map-js/-/source-map-js-1.2.2.tgz",
 1086        "integrity": "sha512-KGj/8Y43x35aZVDtt+J4mK1hoLGHULMYfSkODJNQjNDC3oW1PqPoxMwo0pLUsWM/UEGzON/NxeHywEfNXNP3Vw==",
 1087        "dev": true,
 1088        "license": "BSD-3-Clause",
 1089        "engines": {
 1090          "node": ">=0.10.0"
 1091        }
 1092      },
 1093      "node_modules/std-env": {
 1094        "version": "4.3.0",
 1095        "resolved": "https://registry.npmjs.org/std-env/-/std-env-4.3.0.tgz",
 1096        "integrity": "sha512-OtU/EgQ1kIm5KwqQpBC6ZEMXrZRui11w8zgfTWp8cdO9B8OaPsbA8bTHO2P+HNo1VlUTGMVBwPhydu6poeXiag==",
 1097        "dev": true,
 1098        "license": "MIT"
 1099      },
 1100      "node_modules/tinybench": {
 1101        "version": "6.2.0",
 1102        "resolved": "https://registry.npmjs.org/tinybench/-/tinybench-6.2.0.tgz",
 1103        "integrity": "sha512-78U2TlB2CnVenajOFzf3BKSm0J6oz5L0NV7g32LCPccvYc0lbWvys4d3uUUCS2B1N8PAf2+aekR8i1KbC3HO7Q==",
 1104        "dev": true,
 1105        "license": "MIT",
 1106        "engines": {
 1107          "node": ">=20.0.0"
 1108        }
 1109      },
 1110      "node_modules/tinyexec": {
 1111        "version": "1.3.1",
 1112        "resolved": "https://registry.npmjs.org/tinyexec/-/tinyexec-1.3.1.tgz",
 1113        "integrity": "sha512-GCvB3aoys96IuDFBMcTB46JOR6mdMtAToqwiW8JlWhsoh1mhHi/xn9ss/Dg7N555GiJyEt2qzoG/NHCwM6h1EA==",
 1114        "dev": true,
 1115        "license": "MIT",
 1116        "engines": {
 1117          "node": ">=18"
 1118        }
 1119      },
 1120      "node_modules/tinyglobby": {
 1121        "version": "0.2.17",
 1122        "resolved": "https://registry.npmjs.org/tinyglobby/-/tinyglobby-0.2.17.tgz",
 1123        "integrity": "sha512-wXR/dYpcqKmfWpEdZjiKJOwCNFndD0DMnrW/cYjVGttEkBfVgcLFHoNrlj47mjOVic9yyNu65alsgF4NQyTa2g==",
 1124        "dev": true,
 1125        "license": "MIT",
 1126        "dependencies": {
 1127          "fdir": "^6.5.0",
 1128          "picomatch": "^4.0.4"
 1129        },
 1130        "engines": {
 1131          "node": ">=12.0.0"
 1132        },
 1133        "funding": {
 1134          "url": "https://github.com/sponsors/SuperchupuDev"
 1135        }
 1136      },
 1137      "node_modules/typescript": {
 1138        "version": "5.9.3",
 1139        "resolved": "https://registry.npmjs.org/typescript/-/typescript-5.9.3.tgz",
 1140        "integrity": "sha512-jl1vZzPDinLr9eUt3J/t7V6FgNEw9QjvBPdysz9KfQDD41fQrC2Y4vKQdiaUpFT4bXlb1RHhLpp8wtm6M5TgSw==",
 1141        "dev": true,
 1142        "license": "Apache-2.0",
 1143        "bin": {
 1144          "tsc": "bin/tsc",
 1145          "tsserver": "bin/tsserver"
 1146        },
 1147        "engines": {
 1148          "node": ">=14.17"
 1149        }
 1150      },
 1151      "node_modules/undici-types": {
 1152        "version": "6.21.0",
 1153        "resolved": "https://registry.npmjs.org/undici-types/-/undici-types-6.21.0.tgz",
 1154        "integrity": "sha512-iwDZqg0QAGrg9Rav5H4n0M64c3mkR59cJ6wQp+7C4nI0gsmExaedaYLNO44eT4AtBBwjbTiGPMlt2Md0T9H9JQ==",
 1155        "dev": true,
 1156        "license": "MIT"
 1157      },
 1158      "node_modules/vite": {
 1159        "version": "8.3.0",
 1160        "resolved": "https://registry.npmjs.org/vite/-/vite-8.3.0.tgz",
 1161        "integrity": "sha512-lhZBVvEHefgE+HQZC9O7EBJgCU/nVzFNl7vkS4RE0APtWLP02/8QVIkQtzBxPquh7lq5/78NHipTj7ODQ6XuyQ==",
 1162        "dev": true,
 1163        "license": "MIT",
 1164        "dependencies": {
 1165          "lightningcss": "^1.33.0",
 1166          "picomatch": "^4.0.7",
 1167          "postcss": "^8.5.28",
 1168          "rolldown": "~1.2.6",
 1169          "tinyglobby": "^0.2.17"
 1170        },
 1171        "bin": {
 1172          "vite": "bin/vite.js"
 1173        },
 1174        "engines": {
 1175          "node": "^20.19.0 || >=22.12.0"
 1176        },
 1177        "funding": {
 1178          "url": "https://github.com/vitejs/vite?sponsor=1"
 1179        },
 1180        "optionalDependencies": {
 1181          "fsevents": "~2.3.3"
 1182        },
 1183        "peerDependencies": {
 1184          "@types/node": "^20.19.0 || >=22.12.0",
 1185          "@vitejs/devtools": "^0.7.1",
 1186          "esbuild": "^0.27.0 || ^0.28.0",
 1187          "jiti": ">=1.21.0",
 1188          "less": "^4.0.0",
 1189          "sass": "^1.70.0",
 1190          "sass-embedded": "^1.70.0",
 1191          "stylus": ">=0.54.8",
 1192          "sugarss": "^5.0.0",
 1193          "terser": "^5.16.0",
 1194          "tsx": "^4.8.1",
 1195          "yaml": "^2.4.2"
 1196        },
 1197        "peerDependenciesMeta": {
 1198          "@types/node": {
 1199            "optional": true
 1200          },
 1201          "@vitejs/devtools": {
 1202            "optional": true
 1203          },
 1204          "esbuild": {
 1205            "optional": true
 1206          },
 1207          "jiti": {
 1208            "optional": true
 1209          },
 1210          "less": {
 1211            "optional": true
 1212          },
 1213          "sass": {
 1214            "optional": true
 1215          },
 1216          "sass-embedded": {
 1217            "optional": true
 1218          },
 1219          "stylus": {
 1220            "optional": true
 1221          },
 1222          "sugarss": {
 1223            "optional": true
 1224          },
 1225          "terser": {
 1226            "optional": true
 1227          },
 1228          "tsx": {
 1229            "optional": true
 1230          },
 1231          "yaml": {
 1232            "optional": true
 1233          }
 1234        }
 1235      },
 1236      "node_modules/vitest": {
 1237        "version": "5.0.3",
 1238        "resolved": "https://registry.npmjs.org/vitest/-/vitest-5.0.3.tgz",
 1239        "integrity": "sha512-xMw97S3rjdtj5dkVat7jCsqWBpvchs3RlpQctUqwJD0KkERk40vz2fJ77lDwW/Vzh/pk18eItYAzkodhSes3jQ==",
 1240        "dev": true,
 1241        "license": "MIT",
 1242        "dependencies": {
 1243          "@types/chai": "^5.2.2",
 1244          "@vitest/mocker": "5.0.3",
 1245          "chai": "^6.2.2",
 1246          "es-module-lexer": "^2.3.2",
 1247          "expect-type": "^1.4.0",
 1248          "magic-string": "^1.2.3",
 1249          "obug": "^2.1.4",
 1250          "picomatch": "^4.0.7",
 1251          "std-env": "^4.2.0",
 1252          "tinybench": "^6.1.4",
 1253          "tinyexec": "^1.3.0",
 1254          "tinyglobby": "^0.2.17",
 1255          "why-is-node-running": "3.2.1"
 1256        },
 1257        "bin": {
 1258          "vitest": "vitest.mjs"
 1259        },
 1260        "engines": {
 1261          "node": "^22.12.0 || ^24.0.0 || >=26.0.0"
 1262        },
 1263        "funding": {
 1264          "url": "https://opencollective.com/vitest"
 1265        },
 1266        "peerDependencies": {
 1267          "@edge-runtime/vm": "*",
 1268          "@opentelemetry/api": "^1.9.0",
 1269          "@types/node": "^22.0.0 || >=24.0.0",
 1270          "@vitest/browser-playwright": "5.0.3",
 1271          "@vitest/browser-preview": "5.0.3",
 1272          "@vitest/browser-webdriverio": "^5.0.0-beta.5 || >=5.0.0",
 1273          "@vitest/coverage-istanbul": "5.0.3",
 1274          "@vitest/coverage-v8": "5.0.3",
 1275          "@vitest/ui": "5.0.3",
 1276          "happy-dom": "*",
 1277          "jsdom": "*",
 1278          "vite": "^6.4.0 || ^7.0.0 || ^8.0.0"
 1279        },
 1280        "peerDependenciesMeta": {
 1281          "@edge-runtime/vm": {
 1282            "optional": true
 1283          },
 1284          "@opentelemetry/api": {
 1285            "optional": true
 1286          },
 1287          "@types/node": {
 1288            "optional": true
 1289          },
 1290          "@vitest/browser-playwright": {
 1291            "optional": true
 1292          },
 1293          "@vitest/browser-preview": {
 1294            "optional": true
 1295          },
 1296          "@vitest/browser-webdriverio": {
 1297            "optional": true
 1298          },
 1299          "@vitest/coverage-istanbul": {
 1300            "optional": true
 1301          },
 1302          "@vitest/coverage-v8": {
 1303            "optional": true
 1304          },
 1305          "@vitest/ui": {
 1306            "optional": true
 1307          },
 1308          "happy-dom": {
 1309            "optional": true
 1310          },
 1311          "jsdom": {
 1312            "optional": true
 1313          },
 1314          "vite": {
 1315            "optional": false
 1316          }
 1317        }
 1318      },
 1319      "node_modules/why-is-node-running": {
 1320        "version": "3.2.1",
 1321        "resolved": "https://registry.npmjs.org/why-is-node-running/-/why-is-node-running-3.2.1.tgz",
 1322        "integrity": "sha512-Tb2FUhB4vUsGQlfSquQLYkApkuPAFQXGFzxWKHHumVz2dK+X1RUm/HnID4+TfIGYJ1kTcwOaCk/buYCEJr6YjQ==",
 1323        "dev": true,
 1324        "license": "MIT",
 1325        "bin": {
 1326          "why-is-node-running": "cli.js"
 1327        },
 1328        "engines": {
 1329          "node": ">=20.11"
 1330        }
 1331      },
 1332      "node_modules/zustand": {
 1333        "version": "5.0.15",
 1334        "resolved": "https://registry.npmjs.org/zustand/-/zustand-5.0.15.tgz",
 1335        "integrity": "sha512-MpSEjRiBkA9crSYeOUH32rJC7SVqAbm0Fqcqge/bUi2PPoLcBWKOsG+C8mevmpr8TwXHBVkChbbJiyvkE+i/3A==",
 1336        "license": "MIT",
 1337        "engines": {
 1338          "node": ">=12.20.0"
 1339        },
 1340        "peerDependencies": {
 1341          "@types/react": ">=18.0.0",
 1342          "immer": ">=9.0.6",
 1343          "react": ">=18.0.0",
 1344          "use-sync-external-store": ">=1.2.0"
 1345        },
 1346        "peerDependenciesMeta": {
 1347          "@types/react": {
 1348            "optional": true
 1349          },
 1350          "immer": {
 1351            "optional": true
 1352          },
 1353          "react": {
 1354            "optional": true
 1355          },
 1356          "use-sync-external-store": {
 1357            "optional": true
 1358          }
 1359        }
 1360      }
 1361    }
 1362  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "name": "booster-t2-dashboard", | Configuration field | Sets name to "booster-t2-dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "version": "0.1.0", | Configuration field | Sets version to "0.1.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "lockfileVersion": 3, | Configuration field | Sets lockfileVersion to 3,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "requires": true, | Configuration field | Sets requires to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "packages": { | Configuration field | Sets packages to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "": { | Statement / continuation | Contributes "": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | "name": "booster-t2-dashboard", | Configuration field | Sets name to "booster-t2-dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "version": "0.1.0", | Configuration field | Sets version to "0.1.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "dependencies": { | Configuration field | Sets dependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "@fontsource-variable/inter": "^5.3.0", | Statement / continuation | Contributes "@fontsource-variable/inter": "^5.3.0", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | "@fontsource-variable/jetbrains-mono": "^5.3.0", | Statement / continuation | Contributes "@fontsource-variable/jetbrains-mono": "^5.3.0", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | "lucide-react": "^1.50.0", | Configuration field | Sets lucide-react to "^1.50.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "react": "^19.3.0", | Configuration field | Sets react to "^19.3.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "react-dom": "^19.3.0", | Configuration field | Sets react-dom to "^19.3.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "react-router-dom": "^7.18.4", | Configuration field | Sets react-router-dom to "^7.18.4",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "zustand": "^5.0.15" | Configuration field | Sets zustand to "^5.0.15". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | "devDependencies": { | Configuration field | Sets devDependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | "@types/node": "^22.20.5", | Statement / continuation | Contributes "@types/node": "^22.20.5", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | "@types/react": "^19.3.0", | Statement / continuation | Contributes "@types/react": "^19.3.0", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | "@types/react-dom": "^19.3.0", | Statement / continuation | Contributes "@types/react-dom": "^19.3.0", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | "@vitejs/plugin-react": "^6.1.1", | Statement / continuation | Contributes "@vitejs/plugin-react": "^6.1.1", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | "typescript": "~5.9.3", | Configuration field | Sets typescript to "~5.9.3",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "vite": "^8.3.0", | Configuration field | Sets vite to "^8.3.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | "vitest": "^5.0.3" | Configuration field | Sets vitest to "^5.0.3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | "node_modules/@fontsource-variable/inter": { | Statement / continuation | Contributes "node_modules/@fontsource-variable/inter": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | "version": "5.3.0", | Configuration field | Sets version to "5.3.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | "resolved": "https://registry.npmjs.org/@fontsource-variable/inter/-/inter-5.3.0.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@fontsource-variable/inter/-/inter-5.3.0.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | "integrity": "sha512-OupL48va4JNofb97w6NYeF9S7W/kHNKM0Er8Dem5nqi4jeOLrVJDoE8tZEpnMJmtkvNbB1EIPPwHcdkF6b1oUA==", | Configuration field | Sets integrity to "sha512-OupL48va4JNofb97w6NYeF9S7W/kHNKM0Er8Dem5nqi4jeOLrVJDoE8tZEpnMJmtkvNbB1EIPPwHcdkF6b1oUA==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | "license": "OFL-1.1", | Configuration field | Sets license to "OFL-1.1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "funding": { | Configuration field | Sets funding to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "url": "https://github.com/sponsors/ayuhito" | Configuration field | Sets url to "https://github.com/sponsors/ayuhito". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | "node_modules/@fontsource-variable/jetbrains-mono": { | Statement / continuation | Contributes "node_modules/@fontsource-variable/jetbrains-mono": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | "version": "5.3.0", | Configuration field | Sets version to "5.3.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "resolved": "https://registry.npmjs.org/@fontsource-variable/jetbrains-mono/-/jetbrains-mono-5.3.0.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@fontsource-variable/jetbrains-mono/-/jetbrains-mono-5.3.0.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | "integrity": "sha512-F32xpS2NsGYoQi2ADSkKTgpJj7ozajsGgDJ8woTnqjmIB+dxDIqImjl4pXZVEExu8UFZ2ndhmX18EBS/hdz3Lw==", | Configuration field | Sets integrity to "sha512-F32xpS2NsGYoQi2ADSkKTgpJj7ozajsGgDJ8woTnqjmIB+dxDIqImjl4pXZVEExu8UFZ2ndhmX18EBS/hdz3Lw==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | "license": "OFL-1.1", | Configuration field | Sets license to "OFL-1.1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | "funding": { | Configuration field | Sets funding to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | "url": "https://github.com/sponsors/ayuhito" | Configuration field | Sets url to "https://github.com/sponsors/ayuhito". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | "node_modules/@jridgewell/resolve-uri": { | Statement / continuation | Contributes "node_modules/@jridgewell/resolve-uri": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | "version": "3.1.2", | Configuration field | Sets version to "3.1.2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | "resolved": "https://registry.npmjs.org/@jridgewell/resolve-uri/-/resolve-uri-3.1.2.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@jridgewell/resolve-uri/-/resolve-uri-3.1.2.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "integrity": "sha512-bRISgCIjP20/tbWSPWMEi54QVPRZExkuD9lJL+UIxUKtwVJA8wW1Trb1jMs1RFXo1CBTNZ/5hpC9QvmKWdopKw==", | Configuration field | Sets integrity to "sha512-bRISgCIjP20/tbWSPWMEi54QVPRZExkuD9lJL+UIxUKtwVJA8wW1Trb1jMs1RFXo1CBTNZ/5hpC9QvmKWdopKw==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | "node": "&gt;=6.0.0" | Configuration field | Sets node to "&gt;=6.0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | "node_modules/@jridgewell/sourcemap-codec": { | Statement / continuation | Contributes "node_modules/@jridgewell/sourcemap-codec": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | "version": "1.6.0", | Configuration field | Sets version to "1.6.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | "resolved": "https://registry.npmjs.org/@jridgewell/sourcemap-codec/-/sourcemap-codec-1.6.0.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@jridgewell/sourcemap-codec/-/sourcemap-codec-1.6.0.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | "integrity": "sha512-T7jf+5zgsZHwNJ4lvQ7/aezbyk0nNX+zJVWpmHA7VYsEx7a7qr5Rg5IbtJFqkgze5Y2sruq1RUY8Q837Od7iFw==", | Configuration field | Sets integrity to "sha512-T7jf+5zgsZHwNJ4lvQ7/aezbyk0nNX+zJVWpmHA7VYsEx7a7qr5Rg5IbtJFqkgze5Y2sruq1RUY8Q837Od7iFw==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | "license": "MIT" | Configuration field | Sets license to "MIT". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | "node_modules/@jridgewell/trace-mapping": { | Statement / continuation | Contributes "node_modules/@jridgewell/trace-mapping": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | "version": "0.3.31", | Configuration field | Sets version to "0.3.31",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | "resolved": "https://registry.npmjs.org/@jridgewell/trace-mapping/-/trace-mapping-0.3.31.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@jridgewell/trace-mapping/-/trace-mapping-0.3.31.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 67 | "integrity": "sha512-zzNR+SdQSDJzc8joaeP8QQoCQr8NuYx2dIIytl1QeBEZHJ9uW6hebsrYgbz8hJwUQao3TWCMtmfV8Nu1twOLAw==", | Configuration field | Sets integrity to "sha512-zzNR+SdQSDJzc8joaeP8QQoCQr8NuYx2dIIytl1QeBEZHJ9uW6hebsrYgbz8hJwUQao3TWCMtmfV8Nu1twOLAw==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 68 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 69 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | "dependencies": { | Configuration field | Sets dependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | "@jridgewell/resolve-uri": "^3.1.0", | Statement / continuation | Contributes "@jridgewell/resolve-uri": "^3.1.0", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | "@jridgewell/sourcemap-codec": "^1.4.14" | Statement / continuation | Contributes "@jridgewell/sourcemap-codec": "^1.4.14" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 | "node_modules/@oxc-project/types": { | Statement / continuation | Contributes "node_modules/@oxc-project/types": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | "version": "0.152.0", | Configuration field | Sets version to "0.152.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | "resolved": "https://registry.npmjs.org/@oxc-project/types/-/types-0.152.0.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@oxc-project/types/-/types-0.152.0.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | "integrity": "sha512-oM/5rLBm2tPkg0iBgkH/FOeR3PCDpY19GTgAZjMFM8h9WI9VW7cLgzp6nwtarYKmovavIQZ+Fe/RKX/8C8O/Rw==", | Configuration field | Sets integrity to "sha512-oM/5rLBm2tPkg0iBgkH/FOeR3PCDpY19GTgAZjMFM8h9WI9VW7cLgzp6nwtarYKmovavIQZ+Fe/RKX/8C8O/Rw==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 79 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 80 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 81 | "funding": { | Configuration field | Sets funding to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 82 | "url": "https://github.com/sponsors/oxc-project" | Configuration field | Sets url to "https://github.com/sponsors/oxc-project". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 84 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 85 | "node_modules/@rolldown/binding-android-arm-eabi": { | Statement / continuation | Contributes "node_modules/@rolldown/binding-android-arm-eabi": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | "version": "1.2.12", | Configuration field | Sets version to "1.2.12",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 87 | "resolved": "https://registry.npmjs.org/@rolldown/binding-android-arm-eabi/-/binding-android-arm-eabi-1.2.12.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@rolldown/binding-android-arm-eabi/-/binding-android-arm-eabi-1.2.12.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | "integrity": "sha512-dB/a1214qKfHMXCpgqR4OZT+jS4kTyEXbQGJPqzobt5EwH5rX080pxE37alt3RzvR1bf1Yz/yGqRfrYAxuPw0A==", | Configuration field | Sets integrity to "sha512-dB/a1214qKfHMXCpgqR4OZT+jS4kTyEXbQGJPqzobt5EwH5rX080pxE37alt3RzvR1bf1Yz/yGqRfrYAxuPw0A==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 89 | "cpu": [ | Configuration field | Sets cpu to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 90 | "arm" | Statement / continuation | Contributes "arm" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 93 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 94 | "optional": true, | Configuration field | Sets optional to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 95 | "os": [ | Configuration field | Sets os to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 96 | "android" | Statement / continuation | Contributes "android" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 | "node": "^20.19.0 \|\| &gt;=22.12.0" | Configuration field | Sets node to "^20.19.0 \|\| &gt;=22.12.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 100 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 101 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 | "node_modules/@rolldown/binding-android-arm64": { | Statement / continuation | Contributes "node_modules/@rolldown/binding-android-arm64": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | "version": "1.2.12", | Configuration field | Sets version to "1.2.12",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | "resolved": "https://registry.npmjs.org/@rolldown/binding-android-arm64/-/binding-android-arm64-1.2.12.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@rolldown/binding-android-arm64/-/binding-android-arm64-1.2.12.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 105 | "integrity": "sha512-7KHFgQ5VJxIHcLlrwrc3Xbds7oTNQT7Pgi9gQCJKrd2VGab/UksIOYp6VD8MzCstGxOKMgNamPwUCfxPdP1OHg==", | Configuration field | Sets integrity to "sha512-7KHFgQ5VJxIHcLlrwrc3Xbds7oTNQT7Pgi9gQCJKrd2VGab/UksIOYp6VD8MzCstGxOKMgNamPwUCfxPdP1OHg==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 106 | "cpu": [ | Configuration field | Sets cpu to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 107 | "arm64" | Statement / continuation | Contributes "arm64" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 109 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 111 | "optional": true, | Configuration field | Sets optional to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 112 | "os": [ | Configuration field | Sets os to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 113 | "android" | Statement / continuation | Contributes "android" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | "node": "^20.19.0 \|\| &gt;=22.12.0" | Configuration field | Sets node to "^20.19.0 \|\| &gt;=22.12.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 | "node_modules/@rolldown/binding-darwin-arm64": { | Statement / continuation | Contributes "node_modules/@rolldown/binding-darwin-arm64": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | "version": "1.2.12", | Configuration field | Sets version to "1.2.12",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 121 | "resolved": "https://registry.npmjs.org/@rolldown/binding-darwin-arm64/-/binding-darwin-arm64-1.2.12.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@rolldown/binding-darwin-arm64/-/binding-darwin-arm64-1.2.12.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 122 | "integrity": "sha512-3YIhqHD96nA5SaYNRBR16HnGv4oavZvXfD/ayHM+oYZ0WD/8lBAtf6zQua4kEyAvpqrluKXl0lnOBoiNby7x9w==", | Configuration field | Sets integrity to "sha512-3YIhqHD96nA5SaYNRBR16HnGv4oavZvXfD/ayHM+oYZ0WD/8lBAtf6zQua4kEyAvpqrluKXl0lnOBoiNby7x9w==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | "cpu": [ | Configuration field | Sets cpu to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | "arm64" | Statement / continuation | Contributes "arm64" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 127 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 128 | "optional": true, | Configuration field | Sets optional to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | "os": [ | Configuration field | Sets os to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | "darwin" | Statement / continuation | Contributes "darwin" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 133 | "node": "^20.19.0 \|\| &gt;=22.12.0" | Configuration field | Sets node to "^20.19.0 \|\| &gt;=22.12.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 134 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 135 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 | "node_modules/@rolldown/binding-darwin-x64": { | Statement / continuation | Contributes "node_modules/@rolldown/binding-darwin-x64": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | "version": "1.2.12", | Configuration field | Sets version to "1.2.12",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 138 | "resolved": "https://registry.npmjs.org/@rolldown/binding-darwin-x64/-/binding-darwin-x64-1.2.12.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@rolldown/binding-darwin-x64/-/binding-darwin-x64-1.2.12.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 139 | "integrity": "sha512-UuuJ35MFw4gmFOrE9pEqIV+K3syIKveph+Qc1/ljHZVdoDW4pz/JHR/eMVom+TZGl/5OOvGJOWaOCVt3ZfqhxA==", | Configuration field | Sets integrity to "sha512-UuuJ35MFw4gmFOrE9pEqIV+K3syIKveph+Qc1/ljHZVdoDW4pz/JHR/eMVom+TZGl/5OOvGJOWaOCVt3ZfqhxA==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | "cpu": [ | Configuration field | Sets cpu to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | "x64" | Statement / continuation | Contributes "x64" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 143 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 144 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | "optional": true, | Configuration field | Sets optional to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 146 | "os": [ | Configuration field | Sets os to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 147 | "darwin" | Statement / continuation | Contributes "darwin" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 149 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 150 | "node": "^20.19.0 \|\| &gt;=22.12.0" | Configuration field | Sets node to "^20.19.0 \|\| &gt;=22.12.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 151 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 153 | "node_modules/@rolldown/binding-freebsd-x64": { | Statement / continuation | Contributes "node_modules/@rolldown/binding-freebsd-x64": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 | "version": "1.2.12", | Configuration field | Sets version to "1.2.12",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 155 | "resolved": "https://registry.npmjs.org/@rolldown/binding-freebsd-x64/-/binding-freebsd-x64-1.2.12.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@rolldown/binding-freebsd-x64/-/binding-freebsd-x64-1.2.12.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 156 | "integrity": "sha512-uMvssit0a4W+/7D8CbHUvG719mH3R2jwXAlh/XcPvuHTE0g++LymF88DCGNX0HM2rBOn0xrzgXktIB6fLSJBTQ==", | Configuration field | Sets integrity to "sha512-uMvssit0a4W+/7D8CbHUvG719mH3R2jwXAlh/XcPvuHTE0g++LymF88DCGNX0HM2rBOn0xrzgXktIB6fLSJBTQ==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 157 | "cpu": [ | Configuration field | Sets cpu to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 158 | "x64" | Statement / continuation | Contributes "x64" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 160 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 161 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 162 | "optional": true, | Configuration field | Sets optional to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 163 | "os": [ | Configuration field | Sets os to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 164 | "freebsd" | Statement / continuation | Contributes "freebsd" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 166 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 167 | "node": "^20.19.0 \|\| &gt;=22.12.0" | Configuration field | Sets node to "^20.19.0 \|\| &gt;=22.12.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 168 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 169 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 170 | "node_modules/@rolldown/binding-linux-arm-gnueabihf": { | Statement / continuation | Contributes "node_modules/@rolldown/binding-linux-arm-gnueabihf": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | "version": "1.2.12", | Configuration field | Sets version to "1.2.12",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 172 | "resolved": "https://registry.npmjs.org/@rolldown/binding-linux-arm-gnueabihf/-/binding-linux-arm-gnueabihf-1.2.12.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@rolldown/binding-linux-arm-gnueabihf/-/binding-linux-arm-gnueabihf-1.2.12.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 173 | "integrity": "sha512-XcFu0R0xWnwzSf4IQgFH1rJIckPN1pLy2R+4r9IDB7Yfu/ys9cVqfa4pBrMHj7a3gl8mIR4nRNPg0e5IvEVs6g==", | Configuration field | Sets integrity to "sha512-XcFu0R0xWnwzSf4IQgFH1rJIckPN1pLy2R+4r9IDB7Yfu/ys9cVqfa4pBrMHj7a3gl8mIR4nRNPg0e5IvEVs6g==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 174 | "cpu": [ | Configuration field | Sets cpu to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 175 | "arm" | Statement / continuation | Contributes "arm" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 177 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 178 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 179 | "optional": true, | Configuration field | Sets optional to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 180 | "os": [ | Configuration field | Sets os to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 181 | "linux" | Statement / continuation | Contributes "linux" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 183 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 184 | "node": "^20.19.0 \|\| &gt;=22.12.0" | Configuration field | Sets node to "^20.19.0 \|\| &gt;=22.12.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 185 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 186 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 187 | "node_modules/@rolldown/binding-linux-arm64-gnu": { | Statement / continuation | Contributes "node_modules/@rolldown/binding-linux-arm64-gnu": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 188 | "version": "1.2.12", | Configuration field | Sets version to "1.2.12",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 189 | "resolved": "https://registry.npmjs.org/@rolldown/binding-linux-arm64-gnu/-/binding-linux-arm64-gnu-1.2.12.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@rolldown/binding-linux-arm64-gnu/-/binding-linux-arm64-gnu-1.2.12.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 190 | "integrity": "sha512-260UrKgn8tz39ak+SMDOirKzr7V04M9dWPw5llW00SwBivCZoWcRBKV1d8cXnRkUmSZA3BdiUmBHWk7734Ulpw==", | Configuration field | Sets integrity to "sha512-260UrKgn8tz39ak+SMDOirKzr7V04M9dWPw5llW00SwBivCZoWcRBKV1d8cXnRkUmSZA3BdiUmBHWk7734Ulpw==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 191 | "cpu": [ | Configuration field | Sets cpu to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 192 | "arm64" | Statement / continuation | Contributes "arm64" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 194 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 195 | "libc": [ | Configuration field | Sets libc to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 196 | "glibc" | Statement / continuation | Contributes "glibc" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 198 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 199 | "optional": true, | Configuration field | Sets optional to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 200 | "os": [ | Configuration field | Sets os to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 201 | "linux" | Statement / continuation | Contributes "linux" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 202 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 203 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 204 | "node": "^20.19.0 \|\| &gt;=22.12.0" | Configuration field | Sets node to "^20.19.0 \|\| &gt;=22.12.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 205 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 206 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 207 | "node_modules/@rolldown/binding-linux-arm64-musl": { | Statement / continuation | Contributes "node_modules/@rolldown/binding-linux-arm64-musl": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 208 | "version": "1.2.12", | Configuration field | Sets version to "1.2.12",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 209 | "resolved": "https://registry.npmjs.org/@rolldown/binding-linux-arm64-musl/-/binding-linux-arm64-musl-1.2.12.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@rolldown/binding-linux-arm64-musl/-/binding-linux-arm64-musl-1.2.12.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 210 | "integrity": "sha512-5YK1I9SqDkbPgc1IA8BgDl34suqUS2q0KWnBrirm0E51YjOs6eo6dV6jbQfNE/argHRSvd0QUGgtpIoYx+WWpw==", | Configuration field | Sets integrity to "sha512-5YK1I9SqDkbPgc1IA8BgDl34suqUS2q0KWnBrirm0E51YjOs6eo6dV6jbQfNE/argHRSvd0QUGgtpIoYx+WWpw==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 211 | "cpu": [ | Configuration field | Sets cpu to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 212 | "arm64" | Statement / continuation | Contributes "arm64" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 214 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 215 | "libc": [ | Configuration field | Sets libc to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 216 | "musl" | Statement / continuation | Contributes "musl" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 217 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 218 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 219 | "optional": true, | Configuration field | Sets optional to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 220 | "os": [ | Configuration field | Sets os to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 221 | "linux" | Statement / continuation | Contributes "linux" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 223 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 224 | "node": "^20.19.0 \|\| &gt;=22.12.0" | Configuration field | Sets node to "^20.19.0 \|\| &gt;=22.12.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 225 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 226 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 227 | "node_modules/@rolldown/binding-linux-ppc64-gnu": { | Statement / continuation | Contributes "node_modules/@rolldown/binding-linux-ppc64-gnu": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | "version": "1.2.12", | Configuration field | Sets version to "1.2.12",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 229 | "resolved": "https://registry.npmjs.org/@rolldown/binding-linux-ppc64-gnu/-/binding-linux-ppc64-gnu-1.2.12.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@rolldown/binding-linux-ppc64-gnu/-/binding-linux-ppc64-gnu-1.2.12.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 230 | "integrity": "sha512-Rkcrmp7eFRg74yL5fXEU91JEWbdEPLevWwGtXpmhbjlD1StScbWTmO94Bhly+Mo+ketKYkdmM1vNUKeWSlx8cQ==", | Configuration field | Sets integrity to "sha512-Rkcrmp7eFRg74yL5fXEU91JEWbdEPLevWwGtXpmhbjlD1StScbWTmO94Bhly+Mo+ketKYkdmM1vNUKeWSlx8cQ==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 231 | "cpu": [ | Configuration field | Sets cpu to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 232 | "ppc64" | Statement / continuation | Contributes "ppc64" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 233 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 234 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 235 | "libc": [ | Configuration field | Sets libc to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 236 | "glibc" | Statement / continuation | Contributes "glibc" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 238 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 239 | "optional": true, | Configuration field | Sets optional to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 240 | "os": [ | Configuration field | Sets os to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 241 | "linux" | Statement / continuation | Contributes "linux" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 242 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 243 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 244 | "node": "^20.19.0 \|\| &gt;=22.12.0" | Configuration field | Sets node to "^20.19.0 \|\| &gt;=22.12.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 245 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 246 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 247 | "node_modules/@rolldown/binding-linux-s390x-gnu": { | Statement / continuation | Contributes "node_modules/@rolldown/binding-linux-s390x-gnu": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 248 | "version": "1.2.12", | Configuration field | Sets version to "1.2.12",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 249 | "resolved": "https://registry.npmjs.org/@rolldown/binding-linux-s390x-gnu/-/binding-linux-s390x-gnu-1.2.12.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@rolldown/binding-linux-s390x-gnu/-/binding-linux-s390x-gnu-1.2.12.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 250 | "integrity": "sha512-qvK4DuAsQc2BSjlx+Xr+IzOIvvxbGZqxFwdWfG6F518Erj0GGISyQbJ6pIappnOxlNPzNHvo/L0BwB30GZ+zVw==", | Configuration field | Sets integrity to "sha512-qvK4DuAsQc2BSjlx+Xr+IzOIvvxbGZqxFwdWfG6F518Erj0GGISyQbJ6pIappnOxlNPzNHvo/L0BwB30GZ+zVw==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 251 | "cpu": [ | Configuration field | Sets cpu to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 252 | "s390x" | Statement / continuation | Contributes "s390x" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 253 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 254 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 255 | "libc": [ | Configuration field | Sets libc to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 256 | "glibc" | Statement / continuation | Contributes "glibc" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 257 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 258 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 259 | "optional": true, | Configuration field | Sets optional to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 260 | "os": [ | Configuration field | Sets os to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 261 | "linux" | Statement / continuation | Contributes "linux" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 262 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 263 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 264 | "node": "^20.19.0 \|\| &gt;=22.12.0" | Configuration field | Sets node to "^20.19.0 \|\| &gt;=22.12.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 265 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 266 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 267 | "node_modules/@rolldown/binding-linux-x64-gnu": { | Statement / continuation | Contributes "node_modules/@rolldown/binding-linux-x64-gnu": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 268 | "version": "1.2.12", | Configuration field | Sets version to "1.2.12",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 269 | "resolved": "https://registry.npmjs.org/@rolldown/binding-linux-x64-gnu/-/binding-linux-x64-gnu-1.2.12.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@rolldown/binding-linux-x64-gnu/-/binding-linux-x64-gnu-1.2.12.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 270 | "integrity": "sha512-Q9uLBO53Xd4QIq1WOycVQyPP1O4HhraEV2qqb3uTrnVw6QZih9duY4vNXOivL1xoUS1/z+W8eF4NMfl2a8Sdjw==", | Configuration field | Sets integrity to "sha512-Q9uLBO53Xd4QIq1WOycVQyPP1O4HhraEV2qqb3uTrnVw6QZih9duY4vNXOivL1xoUS1/z+W8eF4NMfl2a8Sdjw==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 271 | "cpu": [ | Configuration field | Sets cpu to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 272 | "x64" | Statement / continuation | Contributes "x64" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 273 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 274 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 275 | "libc": [ | Configuration field | Sets libc to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 276 | "glibc" | Statement / continuation | Contributes "glibc" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 277 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 278 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 279 | "optional": true, | Configuration field | Sets optional to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 280 | "os": [ | Configuration field | Sets os to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 281 | "linux" | Statement / continuation | Contributes "linux" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 282 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 283 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 284 | "node": "^20.19.0 \|\| &gt;=22.12.0" | Configuration field | Sets node to "^20.19.0 \|\| &gt;=22.12.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 285 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 286 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 287 | "node_modules/@rolldown/binding-linux-x64-musl": { | Statement / continuation | Contributes "node_modules/@rolldown/binding-linux-x64-musl": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 288 | "version": "1.2.12", | Configuration field | Sets version to "1.2.12",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 289 | "resolved": "https://registry.npmjs.org/@rolldown/binding-linux-x64-musl/-/binding-linux-x64-musl-1.2.12.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@rolldown/binding-linux-x64-musl/-/binding-linux-x64-musl-1.2.12.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 290 | "integrity": "sha512-3IBxWFMjbOZskDPKv8Lf9BCnahlKuHthWkYnyIxOH/QcJrFcS4EmcenthApkwr/5+nEqZlLzeYbxeMaX7A5u4g==", | Configuration field | Sets integrity to "sha512-3IBxWFMjbOZskDPKv8Lf9BCnahlKuHthWkYnyIxOH/QcJrFcS4EmcenthApkwr/5+nEqZlLzeYbxeMaX7A5u4g==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 291 | "cpu": [ | Configuration field | Sets cpu to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 292 | "x64" | Statement / continuation | Contributes "x64" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 293 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 294 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 295 | "libc": [ | Configuration field | Sets libc to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 296 | "musl" | Statement / continuation | Contributes "musl" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 297 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 298 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 299 | "optional": true, | Configuration field | Sets optional to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 300 | "os": [ | Configuration field | Sets os to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 301 | "linux" | Statement / continuation | Contributes "linux" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 302 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 303 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 304 | "node": "^20.19.0 \|\| &gt;=22.12.0" | Configuration field | Sets node to "^20.19.0 \|\| &gt;=22.12.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 305 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 306 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 307 | "node_modules/@rolldown/binding-openharmony-arm64": { | Statement / continuation | Contributes "node_modules/@rolldown/binding-openharmony-arm64": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 308 | "version": "1.2.12", | Configuration field | Sets version to "1.2.12",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 309 | "resolved": "https://registry.npmjs.org/@rolldown/binding-openharmony-arm64/-/binding-openharmony-arm64-1.2.12.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@rolldown/binding-openharmony-arm64/-/binding-openharmony-arm64-1.2.12.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 310 | "integrity": "sha512-xtX61xg4LKPkPWilZU1ynKClz5Gj4bf74LML4r3eVLWumKnGjoEr1OSHQhMdbBDoYTi+yjrujvpZe2pUnqCrrA==", | Configuration field | Sets integrity to "sha512-xtX61xg4LKPkPWilZU1ynKClz5Gj4bf74LML4r3eVLWumKnGjoEr1OSHQhMdbBDoYTi+yjrujvpZe2pUnqCrrA==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 311 | "cpu": [ | Configuration field | Sets cpu to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 312 | "arm64" | Statement / continuation | Contributes "arm64" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 313 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 314 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 315 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 316 | "optional": true, | Configuration field | Sets optional to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 317 | "os": [ | Configuration field | Sets os to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 318 | "openharmony" | Statement / continuation | Contributes "openharmony" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 319 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 320 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 321 | "node": "^20.19.0 \|\| &gt;=22.12.0" | Configuration field | Sets node to "^20.19.0 \|\| &gt;=22.12.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 322 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 323 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 324 | "node_modules/@rolldown/binding-win32-arm64-msvc": { | Statement / continuation | Contributes "node_modules/@rolldown/binding-win32-arm64-msvc": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 325 | "version": "1.2.12", | Configuration field | Sets version to "1.2.12",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 326 | "resolved": "https://registry.npmjs.org/@rolldown/binding-win32-arm64-msvc/-/binding-win32-arm64-msvc-1.2.12.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@rolldown/binding-win32-arm64-msvc/-/binding-win32-arm64-msvc-1.2.12.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 327 | "integrity": "sha512-At7fPB6PCaIjzgIhEZFxuT+BBFqiQibJDT4d3PhiR3f4E7bbMZF4aKblbFfEM3sETRDd1YiQx/+U/g/B/ou5Ew==", | Configuration field | Sets integrity to "sha512-At7fPB6PCaIjzgIhEZFxuT+BBFqiQibJDT4d3PhiR3f4E7bbMZF4aKblbFfEM3sETRDd1YiQx/+U/g/B/ou5Ew==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 328 | "cpu": [ | Configuration field | Sets cpu to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 329 | "arm64" | Statement / continuation | Contributes "arm64" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 330 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 331 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 332 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 333 | "optional": true, | Configuration field | Sets optional to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 334 | "os": [ | Configuration field | Sets os to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 335 | "win32" | Statement / continuation | Contributes "win32" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 336 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 337 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 338 | "node": "^20.19.0 \|\| &gt;=22.12.0" | Configuration field | Sets node to "^20.19.0 \|\| &gt;=22.12.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 339 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 340 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 341 | "node_modules/@rolldown/binding-win32-x64-msvc": { | Statement / continuation | Contributes "node_modules/@rolldown/binding-win32-x64-msvc": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 342 | "version": "1.2.12", | Configuration field | Sets version to "1.2.12",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 343 | "resolved": "https://registry.npmjs.org/@rolldown/binding-win32-x64-msvc/-/binding-win32-x64-msvc-1.2.12.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@rolldown/binding-win32-x64-msvc/-/binding-win32-x64-msvc-1.2.12.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 344 | "integrity": "sha512-WIw2haVKwjuYdXkHaoC0mF8Le71TuCBxjrdKqLbJGctbBABj+ClfmNvtbOnzpq3RokNo5+V1qhtSzJyXorsklQ==", | Configuration field | Sets integrity to "sha512-WIw2haVKwjuYdXkHaoC0mF8Le71TuCBxjrdKqLbJGctbBABj+ClfmNvtbOnzpq3RokNo5+V1qhtSzJyXorsklQ==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 345 | "cpu": [ | Configuration field | Sets cpu to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 346 | "x64" | Statement / continuation | Contributes "x64" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 347 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 348 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 349 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 350 | "optional": true, | Configuration field | Sets optional to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 351 | "os": [ | Configuration field | Sets os to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 352 | "win32" | Statement / continuation | Contributes "win32" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 353 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 354 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 355 | "node": "^20.19.0 \|\| &gt;=22.12.0" | Configuration field | Sets node to "^20.19.0 \|\| &gt;=22.12.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 356 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 357 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 358 | "node_modules/@rolldown/pluginutils": { | Statement / continuation | Contributes "node_modules/@rolldown/pluginutils": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 359 | "version": "1.0.1", | Configuration field | Sets version to "1.0.1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 360 | "resolved": "https://registry.npmjs.org/@rolldown/pluginutils/-/pluginutils-1.0.1.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@rolldown/pluginutils/-/pluginutils-1.0.1.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 361 | "integrity": "sha512-2j9bGt5Jh8hj+vPtgzPtl72j0yRxHAyumoo6TNfAjsLB04UtpSvPbPcDcBMxz7n+9CYB0c1GxQFxYRg2jimqGw==", | Configuration field | Sets integrity to "sha512-2j9bGt5Jh8hj+vPtgzPtl72j0yRxHAyumoo6TNfAjsLB04UtpSvPbPcDcBMxz7n+9CYB0c1GxQFxYRg2jimqGw==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 362 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 363 | "license": "MIT" | Configuration field | Sets license to "MIT". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 364 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 365 | "node_modules/@types/chai": { | Statement / continuation | Contributes "node_modules/@types/chai": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 366 | "version": "5.2.3", | Configuration field | Sets version to "5.2.3",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 367 | "resolved": "https://registry.npmjs.org/@types/chai/-/chai-5.2.3.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@types/chai/-/chai-5.2.3.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 368 | "integrity": "sha512-Mw558oeA9fFbv65/y4mHtXDs9bPnFMZAL/jxdPFUpOHHIXX91mcgEHbS5Lahr+pwZFR8A7GQleRWeI6cGFC2UA==", | Configuration field | Sets integrity to "sha512-Mw558oeA9fFbv65/y4mHtXDs9bPnFMZAL/jxdPFUpOHHIXX91mcgEHbS5Lahr+pwZFR8A7GQleRWeI6cGFC2UA==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 369 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 370 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 371 | "dependencies": { | Configuration field | Sets dependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 372 | "@types/deep-eql": "*", | Statement / continuation | Contributes "@types/deep-eql": "*", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 373 | "assertion-error": "^2.0.1" | Configuration field | Sets assertion-error to "^2.0.1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 374 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 375 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 376 | "node_modules/@types/deep-eql": { | Statement / continuation | Contributes "node_modules/@types/deep-eql": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 377 | "version": "4.0.2", | Configuration field | Sets version to "4.0.2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 378 | "resolved": "https://registry.npmjs.org/@types/deep-eql/-/deep-eql-4.0.2.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@types/deep-eql/-/deep-eql-4.0.2.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 379 | "integrity": "sha512-c9h9dVVMigMPc4bwTvC5dxqtqJZwQPePsWjPlpSOnojbor6pGqdk541lfA7AqFQr5pB1BRdq0juY9db81BwyFw==", | Configuration field | Sets integrity to "sha512-c9h9dVVMigMPc4bwTvC5dxqtqJZwQPePsWjPlpSOnojbor6pGqdk541lfA7AqFQr5pB1BRdq0juY9db81BwyFw==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 380 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 381 | "license": "MIT" | Configuration field | Sets license to "MIT". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 382 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 383 | "node_modules/@types/estree": { | Statement / continuation | Contributes "node_modules/@types/estree": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 384 | "version": "1.0.9", | Configuration field | Sets version to "1.0.9",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 385 | "resolved": "https://registry.npmjs.org/@types/estree/-/estree-1.0.9.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@types/estree/-/estree-1.0.9.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 386 | "integrity": "sha512-GhdPgy1el4/ImP05X05Uw4cw2/M93BCUmnEvWZNStlCzEKME4Fkk+YpoA5OiHNQmoS7Cafb8Xa3Pya8m1Qrzeg==", | Configuration field | Sets integrity to "sha512-GhdPgy1el4/ImP05X05Uw4cw2/M93BCUmnEvWZNStlCzEKME4Fkk+YpoA5OiHNQmoS7Cafb8Xa3Pya8m1Qrzeg==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 387 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 388 | "license": "MIT" | Configuration field | Sets license to "MIT". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 389 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 390 | "node_modules/@types/node": { | Statement / continuation | Contributes "node_modules/@types/node": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 391 | "version": "22.20.5", | Configuration field | Sets version to "22.20.5",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 392 | "resolved": "https://registry.npmjs.org/@types/node/-/node-22.20.5.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@types/node/-/node-22.20.5.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 393 | "integrity": "sha512-U2+DNr+wSjpsTS/wZGYHq7GcwfuSmKiKvoPvK22zwTlRhU91yOniN4qRR5KhIjvif7ysw/dz/hKmfDH0Ris4aA==", | Configuration field | Sets integrity to "sha512-U2+DNr+wSjpsTS/wZGYHq7GcwfuSmKiKvoPvK22zwTlRhU91yOniN4qRR5KhIjvif7ysw/dz/hKmfDH0Ris4aA==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 394 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 395 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 396 | "dependencies": { | Configuration field | Sets dependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 397 | "undici-types": "~6.21.0" | Configuration field | Sets undici-types to "~6.21.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 398 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 399 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 400 | "node_modules/@types/react": { | Statement / continuation | Contributes "node_modules/@types/react": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 401 | "version": "19.3.0", | Configuration field | Sets version to "19.3.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 402 | "resolved": "https://registry.npmjs.org/@types/react/-/react-19.3.0.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@types/react/-/react-19.3.0.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 403 | "integrity": "sha512-N0rFCuH9YoxG9/m61l9MfpJKfmLOVU0em7ipIz6TRgSSkvReLB9vL85GB+yr8Bs5leqpvg96JSwF4ZS1s4viQg==", | Configuration field | Sets integrity to "sha512-N0rFCuH9YoxG9/m61l9MfpJKfmLOVU0em7ipIz6TRgSSkvReLB9vL85GB+yr8Bs5leqpvg96JSwF4ZS1s4viQg==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 404 | "devOptional": true, | Configuration field | Sets devOptional to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 405 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 406 | "dependencies": { | Configuration field | Sets dependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 407 | "csstype": "^3.2.2" | Configuration field | Sets csstype to "^3.2.2". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 408 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 409 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 410 | "node_modules/@types/react-dom": { | Statement / continuation | Contributes "node_modules/@types/react-dom": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 411 | "version": "19.3.0", | Configuration field | Sets version to "19.3.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 412 | "resolved": "https://registry.npmjs.org/@types/react-dom/-/react-dom-19.3.0.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@types/react-dom/-/react-dom-19.3.0.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 413 | "integrity": "sha512-ZI7bU42mZXXKHn/qNLEw2IrbiINU7X5+vfgdixBHkCNpYWXjKgfQ/P+uyGb5CjOLB9UcnTeg3rylQtV2hym44Q==", | Configuration field | Sets integrity to "sha512-ZI7bU42mZXXKHn/qNLEw2IrbiINU7X5+vfgdixBHkCNpYWXjKgfQ/P+uyGb5CjOLB9UcnTeg3rylQtV2hym44Q==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 414 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 415 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 416 | "peerDependencies": { | Configuration field | Sets peerDependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 417 | "@types/react": "^19.3.0" | Statement / continuation | Contributes "@types/react": "^19.3.0" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 418 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 419 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 420 | "node_modules/@vitejs/plugin-react": { | Statement / continuation | Contributes "node_modules/@vitejs/plugin-react": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 421 | "version": "6.1.1", | Configuration field | Sets version to "6.1.1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 422 | "resolved": "https://registry.npmjs.org/@vitejs/plugin-react/-/plugin-react-6.1.1.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@vitejs/plugin-react/-/plugin-react-6.1.1.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 423 | "integrity": "sha512-yxLaQV9gkhS8ezJqCM6+ndU7mDY6gqAg75NQ+0IjwEI8IYOmQCgkRwHKVSfWXW076DsqMo0Dk+0FK1U+M5RgFw==", | Configuration field | Sets integrity to "sha512-yxLaQV9gkhS8ezJqCM6+ndU7mDY6gqAg75NQ+0IjwEI8IYOmQCgkRwHKVSfWXW076DsqMo0Dk+0FK1U+M5RgFw==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 424 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 425 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 426 | "dependencies": { | Configuration field | Sets dependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 427 | "@rolldown/pluginutils": "^1.0.1" | Statement / continuation | Contributes "@rolldown/pluginutils": "^1.0.1" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 428 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 429 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 430 | "node": "^20.19.0 \|\| &gt;=22.12.0" | Configuration field | Sets node to "^20.19.0 \|\| &gt;=22.12.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 431 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 432 | "peerDependencies": { | Configuration field | Sets peerDependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 433 | "@rolldown/plugin-babel": "^0.1.7 \|\| ^0.2.0", | Statement / continuation | Contributes "@rolldown/plugin-babel": "^0.1.7 \|\| ^0.2.0", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 434 | "babel-plugin-react-compiler": "^1.0.0", | Configuration field | Sets babel-plugin-react-compiler to "^1.0.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 435 | "oxc-transform-react": "^0.145.0", | Configuration field | Sets oxc-transform-react to "^0.145.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 436 | "vite": "^8.0.0" | Configuration field | Sets vite to "^8.0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 437 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 438 | "peerDependenciesMeta": { | Configuration field | Sets peerDependenciesMeta to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 439 | "@rolldown/plugin-babel": { | Statement / continuation | Contributes "@rolldown/plugin-babel": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 440 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 441 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 442 | "babel-plugin-react-compiler": { | Configuration field | Sets babel-plugin-react-compiler to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 443 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 444 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 445 | "oxc-transform-react": { | Configuration field | Sets oxc-transform-react to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 446 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 447 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 448 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 449 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 450 | "node_modules/@vitest/mocker": { | Statement / continuation | Contributes "node_modules/@vitest/mocker": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 451 | "version": "5.0.3", | Configuration field | Sets version to "5.0.3",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 452 | "resolved": "https://registry.npmjs.org/@vitest/mocker/-/mocker-5.0.3.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@vitest/mocker/-/mocker-5.0.3.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 453 | "integrity": "sha512-T8sWAIbkSyAjkwTcaEc3Iu0o9A27X1/kdXrizhZkGuSKScRQtRzclfAMpOTcGdXCsqxeWlpGy3XjqaW8CpLORg==", | Configuration field | Sets integrity to "sha512-T8sWAIbkSyAjkwTcaEc3Iu0o9A27X1/kdXrizhZkGuSKScRQtRzclfAMpOTcGdXCsqxeWlpGy3XjqaW8CpLORg==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 454 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 455 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 456 | "dependencies": { | Configuration field | Sets dependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 457 | "@jridgewell/trace-mapping": "0.3.31", | Statement / continuation | Contributes "@jridgewell/trace-mapping": "0.3.31", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 458 | "@vitest/spy": "5.0.3", | Statement / continuation | Contributes "@vitest/spy": "5.0.3", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 459 | "estree-walker": "^3.0.3", | Configuration field | Sets estree-walker to "^3.0.3",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 460 | "magic-string": "^1.2.3" | Configuration field | Sets magic-string to "^1.2.3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 461 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 462 | "funding": { | Configuration field | Sets funding to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 463 | "url": "https://opencollective.com/vitest" | Configuration field | Sets url to "https://opencollective.com/vitest". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 464 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 465 | "peerDependencies": { | Configuration field | Sets peerDependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 466 | "msw": "^2.4.9", | Configuration field | Sets msw to "^2.4.9",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 467 | "vite": "^6.0.0 \|\| ^7.0.0 \|\| ^8.0.0" | Configuration field | Sets vite to "^6.0.0 \|\| ^7.0.0 \|\| ^8.0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 468 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 469 | "peerDependenciesMeta": { | Configuration field | Sets peerDependenciesMeta to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 470 | "msw": { | Configuration field | Sets msw to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 471 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 472 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 473 | "vite": { | Configuration field | Sets vite to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 474 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 475 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 476 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 477 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 478 | "node_modules/@vitest/spy": { | Statement / continuation | Contributes "node_modules/@vitest/spy": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 479 | "version": "5.0.3", | Configuration field | Sets version to "5.0.3",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 480 | "resolved": "https://registry.npmjs.org/@vitest/spy/-/spy-5.0.3.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/@vitest/spy/-/spy-5.0.3.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 481 | "integrity": "sha512-XhFysQTB8AZ+P4gMi+Lpo99vg2AZi0qKpaB9yXQl37+CaMEAPO3iH/wGVnSyL5MPERiLezpqTVtrR6UZH5GCXg==", | Configuration field | Sets integrity to "sha512-XhFysQTB8AZ+P4gMi+Lpo99vg2AZi0qKpaB9yXQl37+CaMEAPO3iH/wGVnSyL5MPERiLezpqTVtrR6UZH5GCXg==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 482 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 483 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 484 | "funding": { | Configuration field | Sets funding to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 485 | "url": "https://opencollective.com/vitest" | Configuration field | Sets url to "https://opencollective.com/vitest". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 486 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 487 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 488 | "node_modules/assertion-error": { | Configuration field | Sets node_modules/assertion-error to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 489 | "version": "2.0.1", | Configuration field | Sets version to "2.0.1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 490 | "resolved": "https://registry.npmjs.org/assertion-error/-/assertion-error-2.0.1.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/assertion-error/-/assertion-error-2.0.1.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 491 | "integrity": "sha512-Izi8RQcffqCeNVgFigKli1ssklIbpHnCYc6AknXGYoB6grJqyeby7jv12JUQgmTAnIDnbck1uxksT4dzN3PWBA==", | Configuration field | Sets integrity to "sha512-Izi8RQcffqCeNVgFigKli1ssklIbpHnCYc6AknXGYoB6grJqyeby7jv12JUQgmTAnIDnbck1uxksT4dzN3PWBA==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 492 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 493 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 494 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 495 | "node": "&gt;=12" | Configuration field | Sets node to "&gt;=12". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 496 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 497 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 498 | "node_modules/chai": { | Configuration field | Sets node_modules/chai to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 499 | "version": "6.3.0", | Configuration field | Sets version to "6.3.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 500 | "resolved": "https://registry.npmjs.org/chai/-/chai-6.3.0.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/chai/-/chai-6.3.0.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 501 | "integrity": "sha512-XWAtwJ6OHO+tj0EKCs0Y2UamnyOxseZWltU4x2U2wh8g4AigdjwvtUjvLP2tqkA/avxHEtzxNaqGq/YGNwckKg==", | Configuration field | Sets integrity to "sha512-XWAtwJ6OHO+tj0EKCs0Y2UamnyOxseZWltU4x2U2wh8g4AigdjwvtUjvLP2tqkA/avxHEtzxNaqGq/YGNwckKg==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 502 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 503 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 504 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 505 | "node": "&gt;=18" | Configuration field | Sets node to "&gt;=18". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 506 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 507 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 508 | "node_modules/cookie": { | Configuration field | Sets node_modules/cookie to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 509 | "version": "1.1.1", | Configuration field | Sets version to "1.1.1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 510 | "resolved": "https://registry.npmjs.org/cookie/-/cookie-1.1.1.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/cookie/-/cookie-1.1.1.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 511 | "integrity": "sha512-ei8Aos7ja0weRpFzJnEA9UHJ/7XQmqglbRwnf2ATjcB9Wq874VKH9kfjjirM6UhU2/E5fFYadylyhFldcqSidQ==", | Configuration field | Sets integrity to "sha512-ei8Aos7ja0weRpFzJnEA9UHJ/7XQmqglbRwnf2ATjcB9Wq874VKH9kfjjirM6UhU2/E5fFYadylyhFldcqSidQ==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 512 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 513 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 514 | "node": "&gt;=18" | Configuration field | Sets node to "&gt;=18". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 515 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 516 | "funding": { | Configuration field | Sets funding to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 517 | "type": "opencollective", | Configuration field | Sets type to "opencollective",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 518 | "url": "https://opencollective.com/express" | Configuration field | Sets url to "https://opencollective.com/express". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 519 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 520 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 521 | "node_modules/csstype": { | Configuration field | Sets node_modules/csstype to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 522 | "version": "3.2.3", | Configuration field | Sets version to "3.2.3",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 523 | "resolved": "https://registry.npmjs.org/csstype/-/csstype-3.2.3.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/csstype/-/csstype-3.2.3.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 524 | "integrity": "sha512-z1HGKcYy2xA8AGQfwrn0PAy+PB7X/GSj3UVJW9qKyn43xWa+gl5nXmU4qqLMRzWVLFC8KusUX8T/0kCiOYpAIQ==", | Configuration field | Sets integrity to "sha512-z1HGKcYy2xA8AGQfwrn0PAy+PB7X/GSj3UVJW9qKyn43xWa+gl5nXmU4qqLMRzWVLFC8KusUX8T/0kCiOYpAIQ==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 525 | "devOptional": true, | Configuration field | Sets devOptional to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 526 | "license": "MIT" | Configuration field | Sets license to "MIT". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 527 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 528 | "node_modules/detect-libc": { | Configuration field | Sets node_modules/detect-libc to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 529 | "version": "2.1.2", | Configuration field | Sets version to "2.1.2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 530 | "resolved": "https://registry.npmjs.org/detect-libc/-/detect-libc-2.1.2.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/detect-libc/-/detect-libc-2.1.2.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 531 | "integrity": "sha512-Btj2BOOO83o3WyH59e8MgXsxEQVcarkUOpEYrubB0urwnN10yQ364rsiByU11nZlqWYZm05i/of7io4mzihBtQ==", | Configuration field | Sets integrity to "sha512-Btj2BOOO83o3WyH59e8MgXsxEQVcarkUOpEYrubB0urwnN10yQ364rsiByU11nZlqWYZm05i/of7io4mzihBtQ==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 532 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 533 | "license": "Apache-2.0", | Configuration field | Sets license to "Apache-2.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 534 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 535 | "node": "&gt;=8" | Configuration field | Sets node to "&gt;=8". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 536 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 537 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 538 | "node_modules/es-module-lexer": { | Configuration field | Sets node_modules/es-module-lexer to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 539 | "version": "2.3.2", | Configuration field | Sets version to "2.3.2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 540 | "resolved": "https://registry.npmjs.org/es-module-lexer/-/es-module-lexer-2.3.2.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/es-module-lexer/-/es-module-lexer-2.3.2.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 541 | "integrity": "sha512-poHGpORABojJJucnV9KbOavETW8lBVnphkW77ER5/BQ5Fz7oXSoCNek7IH3vR5nRjdsEz926ibFYX8KtLQmdyw==", | Configuration field | Sets integrity to "sha512-poHGpORABojJJucnV9KbOavETW8lBVnphkW77ER5/BQ5Fz7oXSoCNek7IH3vR5nRjdsEz926ibFYX8KtLQmdyw==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 542 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 543 | "license": "MIT" | Configuration field | Sets license to "MIT". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 544 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 545 | "node_modules/estree-walker": { | Configuration field | Sets node_modules/estree-walker to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 546 | "version": "3.0.3", | Configuration field | Sets version to "3.0.3",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 547 | "resolved": "https://registry.npmjs.org/estree-walker/-/estree-walker-3.0.3.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/estree-walker/-/estree-walker-3.0.3.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 548 | "integrity": "sha512-7RUKfXgSMMkzt6ZuXmqapOurLGPPfgj6l9uRZ7lRGolvk0y2yocc35LdcxKC5PQZdn2DMqioAQ2NoWcrTKmm6g==", | Configuration field | Sets integrity to "sha512-7RUKfXgSMMkzt6ZuXmqapOurLGPPfgj6l9uRZ7lRGolvk0y2yocc35LdcxKC5PQZdn2DMqioAQ2NoWcrTKmm6g==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 549 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 550 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 551 | "dependencies": { | Configuration field | Sets dependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 552 | "@types/estree": "^1.0.0" | Statement / continuation | Contributes "@types/estree": "^1.0.0" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 553 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 554 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 555 | "node_modules/expect-type": { | Configuration field | Sets node_modules/expect-type to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 556 | "version": "1.4.0", | Configuration field | Sets version to "1.4.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 557 | "resolved": "https://registry.npmjs.org/expect-type/-/expect-type-1.4.0.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/expect-type/-/expect-type-1.4.0.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 558 | "integrity": "sha512-KfYbmpRm0VbLjEvVa9yGwCi9GI34xvi7A/HXYWQO65CSD2u3MczUJSuwXKFIxlGsgBQizV9q5J9NHj4VG0n+pA==", | Configuration field | Sets integrity to "sha512-KfYbmpRm0VbLjEvVa9yGwCi9GI34xvi7A/HXYWQO65CSD2u3MczUJSuwXKFIxlGsgBQizV9q5J9NHj4VG0n+pA==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 559 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 560 | "license": "Apache-2.0", | Configuration field | Sets license to "Apache-2.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 561 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 562 | "node": "&gt;=12.0.0" | Configuration field | Sets node to "&gt;=12.0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 563 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 564 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 565 | "node_modules/fdir": { | Configuration field | Sets node_modules/fdir to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 566 | "version": "6.5.0", | Configuration field | Sets version to "6.5.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 567 | "resolved": "https://registry.npmjs.org/fdir/-/fdir-6.5.0.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/fdir/-/fdir-6.5.0.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 568 | "integrity": "sha512-tIbYtZbucOs0BRGqPJkshJUYdL+SDH7dVM8gjy+ERp3WAUjLEFJE+02kanyHtwjWOnwrKYBiwAmM0p4kLJAnXg==", | Configuration field | Sets integrity to "sha512-tIbYtZbucOs0BRGqPJkshJUYdL+SDH7dVM8gjy+ERp3WAUjLEFJE+02kanyHtwjWOnwrKYBiwAmM0p4kLJAnXg==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 569 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 570 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 571 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 572 | "node": "&gt;=12.0.0" | Configuration field | Sets node to "&gt;=12.0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 573 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 574 | "peerDependencies": { | Configuration field | Sets peerDependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 575 | "picomatch": "^3 \|\| ^4" | Configuration field | Sets picomatch to "^3 \|\| ^4". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 576 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 577 | "peerDependenciesMeta": { | Configuration field | Sets peerDependenciesMeta to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 578 | "picomatch": { | Configuration field | Sets picomatch to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 579 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 580 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 581 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 582 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 583 | "node_modules/fsevents": { | Configuration field | Sets node_modules/fsevents to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 584 | "version": "2.3.3", | Configuration field | Sets version to "2.3.3",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 585 | "resolved": "https://registry.npmjs.org/fsevents/-/fsevents-2.3.3.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/fsevents/-/fsevents-2.3.3.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 586 | "integrity": "sha512-5xoDfX+fL7faATnagmWPpbFtwh/R77WmMMqqHGS65C3vvB0YHrgF+B1YmZ3441tMj5n63k0212XNoJwzlhffQw==", | Configuration field | Sets integrity to "sha512-5xoDfX+fL7faATnagmWPpbFtwh/R77WmMMqqHGS65C3vvB0YHrgF+B1YmZ3441tMj5n63k0212XNoJwzlhffQw==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 587 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 588 | "hasInstallScript": true, | Configuration field | Sets hasInstallScript to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 589 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 590 | "optional": true, | Configuration field | Sets optional to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 591 | "os": [ | Configuration field | Sets os to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 592 | "darwin" | Statement / continuation | Contributes "darwin" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 593 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 594 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 595 | "node": "^8.16.0 \|\| ^10.6.0 \|\| &gt;=11.0.0" | Configuration field | Sets node to "^8.16.0 \|\| ^10.6.0 \|\| &gt;=11.0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 596 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 597 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 598 | "node_modules/lightningcss": { | Configuration field | Sets node_modules/lightningcss to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 599 | "version": "1.33.0", | Configuration field | Sets version to "1.33.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 600 | "resolved": "https://registry.npmjs.org/lightningcss/-/lightningcss-1.33.0.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/lightningcss/-/lightningcss-1.33.0.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 601 | "integrity": "sha512-WkUDrojuJs0xkgGf2udWxa3yGBRxPtxUkB79i6aCZLRgc7PM8fZe9TosfPDcvEpQZbuFASnHYmRLBLUbmLOIIA==", | Configuration field | Sets integrity to "sha512-WkUDrojuJs0xkgGf2udWxa3yGBRxPtxUkB79i6aCZLRgc7PM8fZe9TosfPDcvEpQZbuFASnHYmRLBLUbmLOIIA==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 602 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 603 | "license": "MPL-2.0", | Configuration field | Sets license to "MPL-2.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 604 | "dependencies": { | Configuration field | Sets dependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 605 | "detect-libc": "^2.0.3" | Configuration field | Sets detect-libc to "^2.0.3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 606 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 607 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 608 | "node": "&gt;= 12.0.0" | Configuration field | Sets node to "&gt;= 12.0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 609 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 610 | "funding": { | Configuration field | Sets funding to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 611 | "type": "opencollective", | Configuration field | Sets type to "opencollective",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 612 | "url": "https://opencollective.com/parcel" | Configuration field | Sets url to "https://opencollective.com/parcel". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 613 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 614 | "optionalDependencies": { | Configuration field | Sets optionalDependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 615 | "lightningcss-android-arm64": "1.33.0", | Configuration field | Sets lightningcss-android-arm64 to "1.33.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 616 | "lightningcss-darwin-arm64": "1.33.0", | Configuration field | Sets lightningcss-darwin-arm64 to "1.33.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 617 | "lightningcss-darwin-x64": "1.33.0", | Configuration field | Sets lightningcss-darwin-x64 to "1.33.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 618 | "lightningcss-freebsd-x64": "1.33.0", | Configuration field | Sets lightningcss-freebsd-x64 to "1.33.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 619 | "lightningcss-linux-arm-gnueabihf": "1.33.0", | Configuration field | Sets lightningcss-linux-arm-gnueabihf to "1.33.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 620 | "lightningcss-linux-arm64-gnu": "1.33.0", | Configuration field | Sets lightningcss-linux-arm64-gnu to "1.33.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 621 | "lightningcss-linux-arm64-musl": "1.33.0", | Configuration field | Sets lightningcss-linux-arm64-musl to "1.33.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 622 | "lightningcss-linux-x64-gnu": "1.33.0", | Configuration field | Sets lightningcss-linux-x64-gnu to "1.33.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 623 | "lightningcss-linux-x64-musl": "1.33.0", | Configuration field | Sets lightningcss-linux-x64-musl to "1.33.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 624 | "lightningcss-win32-arm64-msvc": "1.33.0", | Configuration field | Sets lightningcss-win32-arm64-msvc to "1.33.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 625 | "lightningcss-win32-x64-msvc": "1.33.0" | Configuration field | Sets lightningcss-win32-x64-msvc to "1.33.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 626 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 627 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 628 | "node_modules/lightningcss-android-arm64": { | Configuration field | Sets node_modules/lightningcss-android-arm64 to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 629 | "version": "1.33.0", | Configuration field | Sets version to "1.33.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 630 | "resolved": "https://registry.npmjs.org/lightningcss-android-arm64/-/lightningcss-android-arm64-1.33.0.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/lightningcss-android-arm64/-/lightningcss-android-arm64-1.33.0.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 631 | "integrity": "sha512-gEpRTalKdosp4Bb8qWtc2iOgE5SeIHlpS1up9bFq2wAyYhl1UdTObYiHe98zEM9SQvSoqQZ1IQD0JNpg3Ml5pg==", | Configuration field | Sets integrity to "sha512-gEpRTalKdosp4Bb8qWtc2iOgE5SeIHlpS1up9bFq2wAyYhl1UdTObYiHe98zEM9SQvSoqQZ1IQD0JNpg3Ml5pg==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 632 | "cpu": [ | Configuration field | Sets cpu to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 633 | "arm64" | Statement / continuation | Contributes "arm64" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 634 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 635 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 636 | "license": "MPL-2.0", | Configuration field | Sets license to "MPL-2.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 637 | "optional": true, | Configuration field | Sets optional to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 638 | "os": [ | Configuration field | Sets os to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 639 | "android" | Statement / continuation | Contributes "android" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 640 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 641 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 642 | "node": "&gt;= 12.0.0" | Configuration field | Sets node to "&gt;= 12.0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 643 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 644 | "funding": { | Configuration field | Sets funding to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 645 | "type": "opencollective", | Configuration field | Sets type to "opencollective",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 646 | "url": "https://opencollective.com/parcel" | Configuration field | Sets url to "https://opencollective.com/parcel". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 647 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 648 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 649 | "node_modules/lightningcss-darwin-arm64": { | Configuration field | Sets node_modules/lightningcss-darwin-arm64 to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 650 | "version": "1.33.0", | Configuration field | Sets version to "1.33.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 651 | "resolved": "https://registry.npmjs.org/lightningcss-darwin-arm64/-/lightningcss-darwin-arm64-1.33.0.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/lightningcss-darwin-arm64/-/lightningcss-darwin-arm64-1.33.0.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 652 | "integrity": "sha512-Sciaz8eenNTKn9b3t7+xr0ipTp9YxKQY4npwQ3mrRuL0BAVHBLyZxofhaKBAVtzmtRZ/zTyo0/to4B1uWG/Djg==", | Configuration field | Sets integrity to "sha512-Sciaz8eenNTKn9b3t7+xr0ipTp9YxKQY4npwQ3mrRuL0BAVHBLyZxofhaKBAVtzmtRZ/zTyo0/to4B1uWG/Djg==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 653 | "cpu": [ | Configuration field | Sets cpu to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 654 | "arm64" | Statement / continuation | Contributes "arm64" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 655 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 656 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 657 | "license": "MPL-2.0", | Configuration field | Sets license to "MPL-2.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 658 | "optional": true, | Configuration field | Sets optional to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 659 | "os": [ | Configuration field | Sets os to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 660 | "darwin" | Statement / continuation | Contributes "darwin" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 661 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 662 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 663 | "node": "&gt;= 12.0.0" | Configuration field | Sets node to "&gt;= 12.0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 664 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 665 | "funding": { | Configuration field | Sets funding to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 666 | "type": "opencollective", | Configuration field | Sets type to "opencollective",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 667 | "url": "https://opencollective.com/parcel" | Configuration field | Sets url to "https://opencollective.com/parcel". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 668 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 669 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 670 | "node_modules/lightningcss-darwin-x64": { | Configuration field | Sets node_modules/lightningcss-darwin-x64 to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 671 | "version": "1.33.0", | Configuration field | Sets version to "1.33.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 672 | "resolved": "https://registry.npmjs.org/lightningcss-darwin-x64/-/lightningcss-darwin-x64-1.33.0.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/lightningcss-darwin-x64/-/lightningcss-darwin-x64-1.33.0.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 673 | "integrity": "sha512-Z5UPAxzrjlWNNyGy6i65cJzzvgJ5D3T6wMvs+gWpY9d7qRhANrxqAp6LhxIgZhWEw18RfJTGcRxjuLIBr+m8XQ==", | Configuration field | Sets integrity to "sha512-Z5UPAxzrjlWNNyGy6i65cJzzvgJ5D3T6wMvs+gWpY9d7qRhANrxqAp6LhxIgZhWEw18RfJTGcRxjuLIBr+m8XQ==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 674 | "cpu": [ | Configuration field | Sets cpu to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 675 | "x64" | Statement / continuation | Contributes "x64" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 676 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 677 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 678 | "license": "MPL-2.0", | Configuration field | Sets license to "MPL-2.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 679 | "optional": true, | Configuration field | Sets optional to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 680 | "os": [ | Configuration field | Sets os to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 681 | "darwin" | Statement / continuation | Contributes "darwin" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 682 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 683 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 684 | "node": "&gt;= 12.0.0" | Configuration field | Sets node to "&gt;= 12.0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 685 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 686 | "funding": { | Configuration field | Sets funding to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 687 | "type": "opencollective", | Configuration field | Sets type to "opencollective",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 688 | "url": "https://opencollective.com/parcel" | Configuration field | Sets url to "https://opencollective.com/parcel". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 689 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 690 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 691 | "node_modules/lightningcss-freebsd-x64": { | Configuration field | Sets node_modules/lightningcss-freebsd-x64 to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 692 | "version": "1.33.0", | Configuration field | Sets version to "1.33.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 693 | "resolved": "https://registry.npmjs.org/lightningcss-freebsd-x64/-/lightningcss-freebsd-x64-1.33.0.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/lightningcss-freebsd-x64/-/lightningcss-freebsd-x64-1.33.0.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 694 | "integrity": "sha512-QQM/Ti/hQajJwCY+RiWuCZ9sdtI/XQk7nDK5vC8kkdwixezOlDgvDx7+RT+QjK6FcFT4MpsuoBnHIo/O3StRRg==", | Configuration field | Sets integrity to "sha512-QQM/Ti/hQajJwCY+RiWuCZ9sdtI/XQk7nDK5vC8kkdwixezOlDgvDx7+RT+QjK6FcFT4MpsuoBnHIo/O3StRRg==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 695 | "cpu": [ | Configuration field | Sets cpu to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 696 | "x64" | Statement / continuation | Contributes "x64" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 697 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 698 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 699 | "license": "MPL-2.0", | Configuration field | Sets license to "MPL-2.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 700 | "optional": true, | Configuration field | Sets optional to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 701 | "os": [ | Configuration field | Sets os to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 702 | "freebsd" | Statement / continuation | Contributes "freebsd" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 703 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 704 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 705 | "node": "&gt;= 12.0.0" | Configuration field | Sets node to "&gt;= 12.0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 706 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 707 | "funding": { | Configuration field | Sets funding to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 708 | "type": "opencollective", | Configuration field | Sets type to "opencollective",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 709 | "url": "https://opencollective.com/parcel" | Configuration field | Sets url to "https://opencollective.com/parcel". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 710 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 711 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 712 | "node_modules/lightningcss-linux-arm-gnueabihf": { | Configuration field | Sets node_modules/lightningcss-linux-arm-gnueabihf to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 713 | "version": "1.33.0", | Configuration field | Sets version to "1.33.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 714 | "resolved": "https://registry.npmjs.org/lightningcss-linux-arm-gnueabihf/-/lightningcss-linux-arm-gnueabihf-1.33.0.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/lightningcss-linux-arm-gnueabihf/-/lightningcss-linux-arm-gnueabihf-1.33.0.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 715 | "integrity": "sha512-N7FVBe6iS24MlM6R/4RBTxGhQheZGs7tiQ9U32UtF75NzP5Q7xWPRqLBCKxlRQRk3rY1jCIPLzx7WzOhuUIRLQ==", | Configuration field | Sets integrity to "sha512-N7FVBe6iS24MlM6R/4RBTxGhQheZGs7tiQ9U32UtF75NzP5Q7xWPRqLBCKxlRQRk3rY1jCIPLzx7WzOhuUIRLQ==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 716 | "cpu": [ | Configuration field | Sets cpu to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 717 | "arm" | Statement / continuation | Contributes "arm" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 718 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 719 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 720 | "license": "MPL-2.0", | Configuration field | Sets license to "MPL-2.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 721 | "optional": true, | Configuration field | Sets optional to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 722 | "os": [ | Configuration field | Sets os to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 723 | "linux" | Statement / continuation | Contributes "linux" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 724 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 725 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 726 | "node": "&gt;= 12.0.0" | Configuration field | Sets node to "&gt;= 12.0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 727 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 728 | "funding": { | Configuration field | Sets funding to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 729 | "type": "opencollective", | Configuration field | Sets type to "opencollective",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 730 | "url": "https://opencollective.com/parcel" | Configuration field | Sets url to "https://opencollective.com/parcel". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 731 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 732 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 733 | "node_modules/lightningcss-linux-arm64-gnu": { | Configuration field | Sets node_modules/lightningcss-linux-arm64-gnu to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 734 | "version": "1.33.0", | Configuration field | Sets version to "1.33.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 735 | "resolved": "https://registry.npmjs.org/lightningcss-linux-arm64-gnu/-/lightningcss-linux-arm64-gnu-1.33.0.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/lightningcss-linux-arm64-gnu/-/lightningcss-linux-arm64-gnu-1.33.0.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 736 | "integrity": "sha512-j2v/itmy4HlNxlc6voKXYgBqNi0Ng2LShg4z7GufpEgs05P+2suBVyi9I6YHq5uoVFx9ETin3eCEhLVyXGQnKg==", | Configuration field | Sets integrity to "sha512-j2v/itmy4HlNxlc6voKXYgBqNi0Ng2LShg4z7GufpEgs05P+2suBVyi9I6YHq5uoVFx9ETin3eCEhLVyXGQnKg==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 737 | "cpu": [ | Configuration field | Sets cpu to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 738 | "arm64" | Statement / continuation | Contributes "arm64" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 739 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 740 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 741 | "libc": [ | Configuration field | Sets libc to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 742 | "glibc" | Statement / continuation | Contributes "glibc" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 743 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 744 | "license": "MPL-2.0", | Configuration field | Sets license to "MPL-2.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 745 | "optional": true, | Configuration field | Sets optional to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 746 | "os": [ | Configuration field | Sets os to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 747 | "linux" | Statement / continuation | Contributes "linux" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 748 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 749 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 750 | "node": "&gt;= 12.0.0" | Configuration field | Sets node to "&gt;= 12.0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 751 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 752 | "funding": { | Configuration field | Sets funding to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 753 | "type": "opencollective", | Configuration field | Sets type to "opencollective",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 754 | "url": "https://opencollective.com/parcel" | Configuration field | Sets url to "https://opencollective.com/parcel". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 755 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 756 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 757 | "node_modules/lightningcss-linux-arm64-musl": { | Configuration field | Sets node_modules/lightningcss-linux-arm64-musl to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 758 | "version": "1.33.0", | Configuration field | Sets version to "1.33.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 759 | "resolved": "https://registry.npmjs.org/lightningcss-linux-arm64-musl/-/lightningcss-linux-arm64-musl-1.33.0.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/lightningcss-linux-arm64-musl/-/lightningcss-linux-arm64-musl-1.33.0.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 760 | "integrity": "sha512-yiO5ROMuYQgXbC60yjZU5CYSFZGKXL0HFATXt9mHJn1+zW55oCtMI9NfcVhYLMFDL7gV7oBPon/EmMMGg2OvtQ==", | Configuration field | Sets integrity to "sha512-yiO5ROMuYQgXbC60yjZU5CYSFZGKXL0HFATXt9mHJn1+zW55oCtMI9NfcVhYLMFDL7gV7oBPon/EmMMGg2OvtQ==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 761 | "cpu": [ | Configuration field | Sets cpu to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 762 | "arm64" | Statement / continuation | Contributes "arm64" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 763 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 764 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 765 | "libc": [ | Configuration field | Sets libc to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 766 | "musl" | Statement / continuation | Contributes "musl" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 767 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 768 | "license": "MPL-2.0", | Configuration field | Sets license to "MPL-2.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 769 | "optional": true, | Configuration field | Sets optional to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 770 | "os": [ | Configuration field | Sets os to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 771 | "linux" | Statement / continuation | Contributes "linux" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 772 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 773 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 774 | "node": "&gt;= 12.0.0" | Configuration field | Sets node to "&gt;= 12.0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 775 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 776 | "funding": { | Configuration field | Sets funding to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 777 | "type": "opencollective", | Configuration field | Sets type to "opencollective",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 778 | "url": "https://opencollective.com/parcel" | Configuration field | Sets url to "https://opencollective.com/parcel". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 779 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 780 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 781 | "node_modules/lightningcss-linux-x64-gnu": { | Configuration field | Sets node_modules/lightningcss-linux-x64-gnu to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 782 | "version": "1.33.0", | Configuration field | Sets version to "1.33.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 783 | "resolved": "https://registry.npmjs.org/lightningcss-linux-x64-gnu/-/lightningcss-linux-x64-gnu-1.33.0.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/lightningcss-linux-x64-gnu/-/lightningcss-linux-x64-gnu-1.33.0.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 784 | "integrity": "sha512-ar+Ju7LmcN0Jo4FpL4hpFybwNG9/3A/Br5KW2n2jyODg3MEZXaDYADdemoNS+BDNfMgKvylJLj4S5tyRActuAg==", | Configuration field | Sets integrity to "sha512-ar+Ju7LmcN0Jo4FpL4hpFybwNG9/3A/Br5KW2n2jyODg3MEZXaDYADdemoNS+BDNfMgKvylJLj4S5tyRActuAg==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 785 | "cpu": [ | Configuration field | Sets cpu to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 786 | "x64" | Statement / continuation | Contributes "x64" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 787 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 788 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 789 | "libc": [ | Configuration field | Sets libc to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 790 | "glibc" | Statement / continuation | Contributes "glibc" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 791 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 792 | "license": "MPL-2.0", | Configuration field | Sets license to "MPL-2.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 793 | "optional": true, | Configuration field | Sets optional to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 794 | "os": [ | Configuration field | Sets os to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 795 | "linux" | Statement / continuation | Contributes "linux" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 796 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 797 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 798 | "node": "&gt;= 12.0.0" | Configuration field | Sets node to "&gt;= 12.0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 799 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 800 | "funding": { | Configuration field | Sets funding to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 801 | "type": "opencollective", | Configuration field | Sets type to "opencollective",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 802 | "url": "https://opencollective.com/parcel" | Configuration field | Sets url to "https://opencollective.com/parcel". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 803 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 804 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 805 | "node_modules/lightningcss-linux-x64-musl": { | Configuration field | Sets node_modules/lightningcss-linux-x64-musl to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 806 | "version": "1.33.0", | Configuration field | Sets version to "1.33.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 807 | "resolved": "https://registry.npmjs.org/lightningcss-linux-x64-musl/-/lightningcss-linux-x64-musl-1.33.0.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/lightningcss-linux-x64-musl/-/lightningcss-linux-x64-musl-1.33.0.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 808 | "integrity": "sha512-RYiYbkokw0trfKqqzfF55lginwEPrD3OJDfTuJzFs1MK6iFnDenaz1fqLLtX4ITG3OktJQXOeTaw1awrBAlZPw==", | Configuration field | Sets integrity to "sha512-RYiYbkokw0trfKqqzfF55lginwEPrD3OJDfTuJzFs1MK6iFnDenaz1fqLLtX4ITG3OktJQXOeTaw1awrBAlZPw==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 809 | "cpu": [ | Configuration field | Sets cpu to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 810 | "x64" | Statement / continuation | Contributes "x64" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 811 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 812 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 813 | "libc": [ | Configuration field | Sets libc to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 814 | "musl" | Statement / continuation | Contributes "musl" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 815 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 816 | "license": "MPL-2.0", | Configuration field | Sets license to "MPL-2.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 817 | "optional": true, | Configuration field | Sets optional to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 818 | "os": [ | Configuration field | Sets os to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 819 | "linux" | Statement / continuation | Contributes "linux" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 820 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 821 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 822 | "node": "&gt;= 12.0.0" | Configuration field | Sets node to "&gt;= 12.0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 823 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 824 | "funding": { | Configuration field | Sets funding to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 825 | "type": "opencollective", | Configuration field | Sets type to "opencollective",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 826 | "url": "https://opencollective.com/parcel" | Configuration field | Sets url to "https://opencollective.com/parcel". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 827 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 828 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 829 | "node_modules/lightningcss-win32-arm64-msvc": { | Configuration field | Sets node_modules/lightningcss-win32-arm64-msvc to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 830 | "version": "1.33.0", | Configuration field | Sets version to "1.33.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 831 | "resolved": "https://registry.npmjs.org/lightningcss-win32-arm64-msvc/-/lightningcss-win32-arm64-msvc-1.33.0.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/lightningcss-win32-arm64-msvc/-/lightningcss-win32-arm64-msvc-1.33.0.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 832 | "integrity": "sha512-1K+MPfLSFVpphzpdbfkhlWk6wBrTObBzS2T6db10PNOZgR9GoVsAWzwNyuhUYYbTp23j+4RrncfujZ4uAzXvwA==", | Configuration field | Sets integrity to "sha512-1K+MPfLSFVpphzpdbfkhlWk6wBrTObBzS2T6db10PNOZgR9GoVsAWzwNyuhUYYbTp23j+4RrncfujZ4uAzXvwA==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 833 | "cpu": [ | Configuration field | Sets cpu to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 834 | "arm64" | Statement / continuation | Contributes "arm64" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 835 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 836 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 837 | "license": "MPL-2.0", | Configuration field | Sets license to "MPL-2.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 838 | "optional": true, | Configuration field | Sets optional to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 839 | "os": [ | Configuration field | Sets os to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 840 | "win32" | Statement / continuation | Contributes "win32" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 841 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 842 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 843 | "node": "&gt;= 12.0.0" | Configuration field | Sets node to "&gt;= 12.0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 844 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 845 | "funding": { | Configuration field | Sets funding to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 846 | "type": "opencollective", | Configuration field | Sets type to "opencollective",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 847 | "url": "https://opencollective.com/parcel" | Configuration field | Sets url to "https://opencollective.com/parcel". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 848 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 849 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 850 | "node_modules/lightningcss-win32-x64-msvc": { | Configuration field | Sets node_modules/lightningcss-win32-x64-msvc to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 851 | "version": "1.33.0", | Configuration field | Sets version to "1.33.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 852 | "resolved": "https://registry.npmjs.org/lightningcss-win32-x64-msvc/-/lightningcss-win32-x64-msvc-1.33.0.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/lightningcss-win32-x64-msvc/-/lightningcss-win32-x64-msvc-1.33.0.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 853 | "integrity": "sha512-OlEICDx/Xl0FqSp4bry8zFnCvGpig3Gl4gCquvYwHuqJKEC1+n9NgDniFvqHGmMv1ZkqDJrDqKKSykTDX+ehuA==", | Configuration field | Sets integrity to "sha512-OlEICDx/Xl0FqSp4bry8zFnCvGpig3Gl4gCquvYwHuqJKEC1+n9NgDniFvqHGmMv1ZkqDJrDqKKSykTDX+ehuA==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 854 | "cpu": [ | Configuration field | Sets cpu to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 855 | "x64" | Statement / continuation | Contributes "x64" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 856 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 857 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 858 | "license": "MPL-2.0", | Configuration field | Sets license to "MPL-2.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 859 | "optional": true, | Configuration field | Sets optional to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 860 | "os": [ | Configuration field | Sets os to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 861 | "win32" | Statement / continuation | Contributes "win32" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 862 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 863 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 864 | "node": "&gt;= 12.0.0" | Configuration field | Sets node to "&gt;= 12.0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 865 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 866 | "funding": { | Configuration field | Sets funding to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 867 | "type": "opencollective", | Configuration field | Sets type to "opencollective",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 868 | "url": "https://opencollective.com/parcel" | Configuration field | Sets url to "https://opencollective.com/parcel". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 869 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 870 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 871 | "node_modules/lucide-react": { | Configuration field | Sets node_modules/lucide-react to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 872 | "version": "1.50.0", | Configuration field | Sets version to "1.50.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 873 | "resolved": "https://registry.npmjs.org/lucide-react/-/lucide-react-1.50.0.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/lucide-react/-/lucide-react-1.50.0.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 874 | "integrity": "sha512-RqHPQtKX6S9IE1xOL4oTHHsVQbcwJWTnmlxI6AdI9IpOwKiy7q+COPCQyMepI/Qu1x3h7sunpyEMvqtgFbgNiQ==", | Configuration field | Sets integrity to "sha512-RqHPQtKX6S9IE1xOL4oTHHsVQbcwJWTnmlxI6AdI9IpOwKiy7q+COPCQyMepI/Qu1x3h7sunpyEMvqtgFbgNiQ==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 875 | "license": "ISC", | Configuration field | Sets license to "ISC",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 876 | "peerDependencies": { | Configuration field | Sets peerDependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 877 | "@types/react": "*", | Statement / continuation | Contributes "@types/react": "*", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 878 | "react": "^16.5.1 \|\| ^17.0.0 \|\| ^18.0.0 \|\| ^19.0.0" | Configuration field | Sets react to "^16.5.1 \|\| ^17.0.0 \|\| ^18.0.0 \|\| ^19.0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 879 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 880 | "peerDependenciesMeta": { | Configuration field | Sets peerDependenciesMeta to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 881 | "@types/react": { | Statement / continuation | Contributes "@types/react": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 882 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 883 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 884 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 885 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 886 | "node_modules/magic-string": { | Configuration field | Sets node_modules/magic-string to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 887 | "version": "1.4.2", | Configuration field | Sets version to "1.4.2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 888 | "resolved": "https://registry.npmjs.org/magic-string/-/magic-string-1.4.2.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/magic-string/-/magic-string-1.4.2.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 889 | "integrity": "sha512-vG+rjFRj1PqdIBozIxAGMjPlOhaVe+GXpbttY/iSK7rGcJRMlwNJO7dcUwmUqkymsFLJiNGI06t4D7Fr7yRC9g==", | Configuration field | Sets integrity to "sha512-vG+rjFRj1PqdIBozIxAGMjPlOhaVe+GXpbttY/iSK7rGcJRMlwNJO7dcUwmUqkymsFLJiNGI06t4D7Fr7yRC9g==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 890 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 891 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 892 | "dependencies": { | Configuration field | Sets dependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 893 | "@jridgewell/sourcemap-codec": "^1.6.0" | Statement / continuation | Contributes "@jridgewell/sourcemap-codec": "^1.6.0" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 894 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 895 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 896 | "node_modules/nanoid": { | Configuration field | Sets node_modules/nanoid to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 897 | "version": "3.3.19", | Configuration field | Sets version to "3.3.19",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 898 | "resolved": "https://registry.npmjs.org/nanoid/-/nanoid-3.3.19.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/nanoid/-/nanoid-3.3.19.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 899 | "integrity": "sha512-Y2tUNy4ouw6tq5oDSKeQYGOyhkUBhNOcGV/02KC+6kd9eDGqdZd++mjMiIDilrBYvjEnCYvVtsuHCuP+okSfug==", | Configuration field | Sets integrity to "sha512-Y2tUNy4ouw6tq5oDSKeQYGOyhkUBhNOcGV/02KC+6kd9eDGqdZd++mjMiIDilrBYvjEnCYvVtsuHCuP+okSfug==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 900 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 901 | "funding": [ | Configuration field | Sets funding to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 902 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 903 | "type": "github", | Configuration field | Sets type to "github",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 904 | "url": "https://github.com/sponsors/ai" | Configuration field | Sets url to "https://github.com/sponsors/ai". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 905 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 906 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 907 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 908 | "bin": { | Configuration field | Sets bin to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 909 | "nanoid": "bin/nanoid.cjs" | Configuration field | Sets nanoid to "bin/nanoid.cjs". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 910 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 911 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 912 | "node": "^10 \|\| ^12 \|\| ^13.7 \|\| ^14 \|\| &gt;=15.0.1" | Configuration field | Sets node to "^10 \|\| ^12 \|\| ^13.7 \|\| ^14 \|\| &gt;=15.0.1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 913 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 914 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 915 | "node_modules/obug": { | Configuration field | Sets node_modules/obug to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 916 | "version": "2.2.1", | Configuration field | Sets version to "2.2.1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 917 | "resolved": "https://registry.npmjs.org/obug/-/obug-2.2.1.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/obug/-/obug-2.2.1.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 918 | "integrity": "sha512-XrsrhT5sybtKI6wakr2SPOlGZWWYbUXZ7a0jT8/QOeAPau+1X/bSegNe5YR75oJmEZQbKningirmGOEJCIk61Q==", | Configuration field | Sets integrity to "sha512-XrsrhT5sybtKI6wakr2SPOlGZWWYbUXZ7a0jT8/QOeAPau+1X/bSegNe5YR75oJmEZQbKningirmGOEJCIk61Q==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 919 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 920 | "funding": [ | Configuration field | Sets funding to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 921 | "https://github.com/sponsors/sxzz", | Configuration field | Sets https to //github.com/sponsors/sxzz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 922 | "https://opencollective.com/debug" | Configuration field | Sets https to //opencollective.com/debug". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 923 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 924 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 925 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 926 | "node": "&gt;=12.20.0" | Configuration field | Sets node to "&gt;=12.20.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 927 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 928 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 929 | "node_modules/picocolors": { | Configuration field | Sets node_modules/picocolors to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 930 | "version": "1.1.1", | Configuration field | Sets version to "1.1.1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 931 | "resolved": "https://registry.npmjs.org/picocolors/-/picocolors-1.1.1.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/picocolors/-/picocolors-1.1.1.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 932 | "integrity": "sha512-xceH2snhtb5M9liqDsmEw56le376mTZkEX/jEb/RxNFyegNul7eNslCXP9FDj/Lcu0X8KEyMceP2ntpaHrDEVA==", | Configuration field | Sets integrity to "sha512-xceH2snhtb5M9liqDsmEw56le376mTZkEX/jEb/RxNFyegNul7eNslCXP9FDj/Lcu0X8KEyMceP2ntpaHrDEVA==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 933 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 934 | "license": "ISC" | Configuration field | Sets license to "ISC". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 935 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 936 | "node_modules/picomatch": { | Configuration field | Sets node_modules/picomatch to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 937 | "version": "4.0.7", | Configuration field | Sets version to "4.0.7",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 938 | "resolved": "https://registry.npmjs.org/picomatch/-/picomatch-4.0.7.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/picomatch/-/picomatch-4.0.7.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 939 | "integrity": "sha512-qcJu88Q2IWqJsDD529JKMdwGm/dvInW4HvQnRwiH9JtihJvzGOscDtHE3x1pBKeUOTysQ8kVmLnJ2kJu7yhcGA==", | Configuration field | Sets integrity to "sha512-qcJu88Q2IWqJsDD529JKMdwGm/dvInW4HvQnRwiH9JtihJvzGOscDtHE3x1pBKeUOTysQ8kVmLnJ2kJu7yhcGA==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 940 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 941 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 942 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 943 | "node": "&gt;=12" | Configuration field | Sets node to "&gt;=12". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 944 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 945 | "funding": { | Configuration field | Sets funding to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 946 | "url": "https://github.com/sponsors/jonschlinkert" | Configuration field | Sets url to "https://github.com/sponsors/jonschlinkert". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 947 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 948 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 949 | "node_modules/postcss": { | Configuration field | Sets node_modules/postcss to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 950 | "version": "8.5.28", | Configuration field | Sets version to "8.5.28",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 951 | "resolved": "https://registry.npmjs.org/postcss/-/postcss-8.5.28.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/postcss/-/postcss-8.5.28.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 952 | "integrity": "sha512-RRuzqDtt5Y9h3quz5hWhK+TPnsmVs6WwSU6LkJMeY4HstUEDuYTG8UJSdawMRzmzAtV+KEoG8N3Qg2qLy5vM/A==", | Configuration field | Sets integrity to "sha512-RRuzqDtt5Y9h3quz5hWhK+TPnsmVs6WwSU6LkJMeY4HstUEDuYTG8UJSdawMRzmzAtV+KEoG8N3Qg2qLy5vM/A==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 953 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 954 | "funding": [ | Configuration field | Sets funding to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 955 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 956 | "type": "opencollective", | Configuration field | Sets type to "opencollective",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 957 | "url": "https://opencollective.com/postcss/" | Configuration field | Sets url to "https://opencollective.com/postcss/". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 958 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 959 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 960 | "type": "tidelift", | Configuration field | Sets type to "tidelift",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 961 | "url": "https://tidelift.com/funding/github/npm/postcss" | Configuration field | Sets url to "https://tidelift.com/funding/github/npm/postcss". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 962 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 963 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 964 | "type": "github", | Configuration field | Sets type to "github",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 965 | "url": "https://github.com/sponsors/ai" | Configuration field | Sets url to "https://github.com/sponsors/ai". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 966 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 967 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 968 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 969 | "dependencies": { | Configuration field | Sets dependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 970 | "nanoid": "^3.3.18", | Configuration field | Sets nanoid to "^3.3.18",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 971 | "picocolors": "^1.1.1", | Configuration field | Sets picocolors to "^1.1.1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 972 | "source-map-js": "^1.2.1" | Configuration field | Sets source-map-js to "^1.2.1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 973 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 974 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 975 | "node": "^10 \|\| ^12 \|\| &gt;=14" | Configuration field | Sets node to "^10 \|\| ^12 \|\| &gt;=14". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 976 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 977 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 978 | "node_modules/react": { | Configuration field | Sets node_modules/react to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 979 | "version": "19.3.0", | Configuration field | Sets version to "19.3.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 980 | "resolved": "https://registry.npmjs.org/react/-/react-19.3.0.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/react/-/react-19.3.0.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 981 | "integrity": "sha512-E8LUcbtBWt20bbl2YoHfx4ZDBdxVTfOKtCZn9cDSJ4l6/nuoApcpIBcj47t2wZoVX8g2ZHuMHbiShgCR1T5Sog==", | Configuration field | Sets integrity to "sha512-E8LUcbtBWt20bbl2YoHfx4ZDBdxVTfOKtCZn9cDSJ4l6/nuoApcpIBcj47t2wZoVX8g2ZHuMHbiShgCR1T5Sog==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 982 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 983 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 984 | "node": "&gt;=0.10.0" | Configuration field | Sets node to "&gt;=0.10.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 985 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 986 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 987 | "node_modules/react-dom": { | Configuration field | Sets node_modules/react-dom to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 988 | "version": "19.3.0", | Configuration field | Sets version to "19.3.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 989 | "resolved": "https://registry.npmjs.org/react-dom/-/react-dom-19.3.0.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/react-dom/-/react-dom-19.3.0.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 990 | "integrity": "sha512-JDk8dgif51OjFoDE70+OT9ICyYr+69HlmihNwp1+Nsfbna3t5sIiCa9ZJktDmQ4/1b/rn26hIAR2uYXDMr5r0Q==", | Configuration field | Sets integrity to "sha512-JDk8dgif51OjFoDE70+OT9ICyYr+69HlmihNwp1+Nsfbna3t5sIiCa9ZJktDmQ4/1b/rn26hIAR2uYXDMr5r0Q==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 991 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 992 | "dependencies": { | Configuration field | Sets dependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 993 | "scheduler": "^0.28.0" | Configuration field | Sets scheduler to "^0.28.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 994 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 995 | "peerDependencies": { | Configuration field | Sets peerDependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 996 | "react": "^19.3.0" | Configuration field | Sets react to "^19.3.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 997 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 998 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 999 | "node_modules/react-router": { | Configuration field | Sets node_modules/react-router to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1000 | "version": "7.18.4", | Configuration field | Sets version to "7.18.4",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1001 | "resolved": "https://registry.npmjs.org/react-router/-/react-router-7.18.4.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/react-router/-/react-router-7.18.4.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1002 | "integrity": "sha512-PUPQcMhMGRAslLcvtlPz/kmzBEWPhLdgLFrL7pLNepBL6dX0lWj4WD2cUYVgYCuT3jxvghYFg81cDTj44DhetQ==", | Configuration field | Sets integrity to "sha512-PUPQcMhMGRAslLcvtlPz/kmzBEWPhLdgLFrL7pLNepBL6dX0lWj4WD2cUYVgYCuT3jxvghYFg81cDTj44DhetQ==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1003 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1004 | "dependencies": { | Configuration field | Sets dependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1005 | "cookie": "^1.0.1", | Configuration field | Sets cookie to "^1.0.1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1006 | "set-cookie-parser": "^2.6.0" | Configuration field | Sets set-cookie-parser to "^2.6.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1007 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1008 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1009 | "node": "&gt;=20.0.0" | Configuration field | Sets node to "&gt;=20.0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1010 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1011 | "peerDependencies": { | Configuration field | Sets peerDependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1012 | "react": "&gt;=18", | Configuration field | Sets react to "&gt;=18",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1013 | "react-dom": "&gt;=18" | Configuration field | Sets react-dom to "&gt;=18". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1014 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1015 | "peerDependenciesMeta": { | Configuration field | Sets peerDependenciesMeta to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1016 | "react-dom": { | Configuration field | Sets react-dom to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1017 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1018 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1019 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1020 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1021 | "node_modules/react-router-dom": { | Configuration field | Sets node_modules/react-router-dom to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1022 | "version": "7.18.4", | Configuration field | Sets version to "7.18.4",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1023 | "resolved": "https://registry.npmjs.org/react-router-dom/-/react-router-dom-7.18.4.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/react-router-dom/-/react-router-dom-7.18.4.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1024 | "integrity": "sha512-yrfmJHIpDG7taCpqKjT1G5B6q3O2K+RN8/fgNf0lTjCwiPbQ0ei6vXX9ZjQR+7ld8Tr7Z5xmyMnZ8YJrphWQUw==", | Configuration field | Sets integrity to "sha512-yrfmJHIpDG7taCpqKjT1G5B6q3O2K+RN8/fgNf0lTjCwiPbQ0ei6vXX9ZjQR+7ld8Tr7Z5xmyMnZ8YJrphWQUw==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1025 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1026 | "dependencies": { | Configuration field | Sets dependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1027 | "react-router": "7.18.4" | Configuration field | Sets react-router to "7.18.4". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1028 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1029 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1030 | "node": "&gt;=20.0.0" | Configuration field | Sets node to "&gt;=20.0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1031 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1032 | "peerDependencies": { | Configuration field | Sets peerDependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1033 | "react": "&gt;=18", | Configuration field | Sets react to "&gt;=18",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1034 | "react-dom": "&gt;=18" | Configuration field | Sets react-dom to "&gt;=18". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1035 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1036 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1037 | "node_modules/rolldown": { | Configuration field | Sets node_modules/rolldown to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1038 | "version": "1.2.12", | Configuration field | Sets version to "1.2.12",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1039 | "resolved": "https://registry.npmjs.org/rolldown/-/rolldown-1.2.12.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/rolldown/-/rolldown-1.2.12.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1040 | "integrity": "sha512-8wafseiaG80xmXSfqidUNqZcylTlhmPZZt+za2m+js2sFZ8dTNlhIOV2WcbIPx2hgwPBJpEUGFAMZ9bgBBLTSQ==", | Configuration field | Sets integrity to "sha512-8wafseiaG80xmXSfqidUNqZcylTlhmPZZt+za2m+js2sFZ8dTNlhIOV2WcbIPx2hgwPBJpEUGFAMZ9bgBBLTSQ==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1041 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1042 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1043 | "dependencies": { | Configuration field | Sets dependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1044 | "@oxc-project/types": "=0.152.0", | Statement / continuation | Contributes "@oxc-project/types": "=0.152.0", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1045 | "@rolldown/pluginutils": "^1.0.0" | Statement / continuation | Contributes "@rolldown/pluginutils": "^1.0.0" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1046 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1047 | "bin": { | Configuration field | Sets bin to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1048 | "rolldown": "bin/cli.mjs" | Configuration field | Sets rolldown to "bin/cli.mjs". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1049 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1050 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1051 | "node": "^20.19.0 \|\| &gt;=22.12.0" | Configuration field | Sets node to "^20.19.0 \|\| &gt;=22.12.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1052 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1053 | "optionalDependencies": { | Configuration field | Sets optionalDependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1054 | "@rolldown/binding-android-arm-eabi": "1.2.12", | Statement / continuation | Contributes "@rolldown/binding-android-arm-eabi": "1.2.12", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1055 | "@rolldown/binding-android-arm64": "1.2.12", | Statement / continuation | Contributes "@rolldown/binding-android-arm64": "1.2.12", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1056 | "@rolldown/binding-darwin-arm64": "1.2.12", | Statement / continuation | Contributes "@rolldown/binding-darwin-arm64": "1.2.12", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1057 | "@rolldown/binding-darwin-x64": "1.2.12", | Statement / continuation | Contributes "@rolldown/binding-darwin-x64": "1.2.12", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1058 | "@rolldown/binding-freebsd-x64": "1.2.12", | Statement / continuation | Contributes "@rolldown/binding-freebsd-x64": "1.2.12", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1059 | "@rolldown/binding-linux-arm-gnueabihf": "1.2.12", | Statement / continuation | Contributes "@rolldown/binding-linux-arm-gnueabihf": "1.2.12", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1060 | "@rolldown/binding-linux-arm64-gnu": "1.2.12", | Statement / continuation | Contributes "@rolldown/binding-linux-arm64-gnu": "1.2.12", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1061 | "@rolldown/binding-linux-arm64-musl": "1.2.12", | Statement / continuation | Contributes "@rolldown/binding-linux-arm64-musl": "1.2.12", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1062 | "@rolldown/binding-linux-ppc64-gnu": "1.2.12", | Statement / continuation | Contributes "@rolldown/binding-linux-ppc64-gnu": "1.2.12", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1063 | "@rolldown/binding-linux-s390x-gnu": "1.2.12", | Statement / continuation | Contributes "@rolldown/binding-linux-s390x-gnu": "1.2.12", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1064 | "@rolldown/binding-linux-x64-gnu": "1.2.12", | Statement / continuation | Contributes "@rolldown/binding-linux-x64-gnu": "1.2.12", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1065 | "@rolldown/binding-linux-x64-musl": "1.2.12", | Statement / continuation | Contributes "@rolldown/binding-linux-x64-musl": "1.2.12", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1066 | "@rolldown/binding-openharmony-arm64": "1.2.12", | Statement / continuation | Contributes "@rolldown/binding-openharmony-arm64": "1.2.12", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1067 | "@rolldown/binding-win32-arm64-msvc": "1.2.12", | Statement / continuation | Contributes "@rolldown/binding-win32-arm64-msvc": "1.2.12", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1068 | "@rolldown/binding-win32-x64-msvc": "1.2.12" | Statement / continuation | Contributes "@rolldown/binding-win32-x64-msvc": "1.2.12" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1069 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1070 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1071 | "node_modules/scheduler": { | Configuration field | Sets node_modules/scheduler to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1072 | "version": "0.28.0", | Configuration field | Sets version to "0.28.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1073 | "resolved": "https://registry.npmjs.org/scheduler/-/scheduler-0.28.0.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/scheduler/-/scheduler-0.28.0.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1074 | "integrity": "sha512-juorfCmIkIw8tT+p5BXSm6PJjQF/ycEYmKyzURCIt/RaZIhL+PulbQ9Yu2z1HdOJDdqDTlxA1+xKBmHXJsczAw==", | Configuration field | Sets integrity to "sha512-juorfCmIkIw8tT+p5BXSm6PJjQF/ycEYmKyzURCIt/RaZIhL+PulbQ9Yu2z1HdOJDdqDTlxA1+xKBmHXJsczAw==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1075 | "license": "MIT" | Configuration field | Sets license to "MIT". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1076 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1077 | "node_modules/set-cookie-parser": { | Configuration field | Sets node_modules/set-cookie-parser to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1078 | "version": "2.7.2", | Configuration field | Sets version to "2.7.2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1079 | "resolved": "https://registry.npmjs.org/set-cookie-parser/-/set-cookie-parser-2.7.2.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/set-cookie-parser/-/set-cookie-parser-2.7.2.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1080 | "integrity": "sha512-oeM1lpU/UvhTxw+g3cIfxXHyJRc/uidd3yK1P242gzHds0udQBYzs3y8j4gCCW+ZJ7ad0yctld8RYO+bdurlvw==", | Configuration field | Sets integrity to "sha512-oeM1lpU/UvhTxw+g3cIfxXHyJRc/uidd3yK1P242gzHds0udQBYzs3y8j4gCCW+ZJ7ad0yctld8RYO+bdurlvw==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1081 | "license": "MIT" | Configuration field | Sets license to "MIT". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1082 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1083 | "node_modules/source-map-js": { | Configuration field | Sets node_modules/source-map-js to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1084 | "version": "1.2.2", | Configuration field | Sets version to "1.2.2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1085 | "resolved": "https://registry.npmjs.org/source-map-js/-/source-map-js-1.2.2.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/source-map-js/-/source-map-js-1.2.2.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1086 | "integrity": "sha512-KGj/8Y43x35aZVDtt+J4mK1hoLGHULMYfSkODJNQjNDC3oW1PqPoxMwo0pLUsWM/UEGzON/NxeHywEfNXNP3Vw==", | Configuration field | Sets integrity to "sha512-KGj/8Y43x35aZVDtt+J4mK1hoLGHULMYfSkODJNQjNDC3oW1PqPoxMwo0pLUsWM/UEGzON/NxeHywEfNXNP3Vw==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1087 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1088 | "license": "BSD-3-Clause", | Configuration field | Sets license to "BSD-3-Clause",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1089 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1090 | "node": "&gt;=0.10.0" | Configuration field | Sets node to "&gt;=0.10.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1091 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1092 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1093 | "node_modules/std-env": { | Configuration field | Sets node_modules/std-env to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1094 | "version": "4.3.0", | Configuration field | Sets version to "4.3.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1095 | "resolved": "https://registry.npmjs.org/std-env/-/std-env-4.3.0.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/std-env/-/std-env-4.3.0.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1096 | "integrity": "sha512-OtU/EgQ1kIm5KwqQpBC6ZEMXrZRui11w8zgfTWp8cdO9B8OaPsbA8bTHO2P+HNo1VlUTGMVBwPhydu6poeXiag==", | Configuration field | Sets integrity to "sha512-OtU/EgQ1kIm5KwqQpBC6ZEMXrZRui11w8zgfTWp8cdO9B8OaPsbA8bTHO2P+HNo1VlUTGMVBwPhydu6poeXiag==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1097 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1098 | "license": "MIT" | Configuration field | Sets license to "MIT". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1099 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1100 | "node_modules/tinybench": { | Configuration field | Sets node_modules/tinybench to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1101 | "version": "6.2.0", | Configuration field | Sets version to "6.2.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1102 | "resolved": "https://registry.npmjs.org/tinybench/-/tinybench-6.2.0.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/tinybench/-/tinybench-6.2.0.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1103 | "integrity": "sha512-78U2TlB2CnVenajOFzf3BKSm0J6oz5L0NV7g32LCPccvYc0lbWvys4d3uUUCS2B1N8PAf2+aekR8i1KbC3HO7Q==", | Configuration field | Sets integrity to "sha512-78U2TlB2CnVenajOFzf3BKSm0J6oz5L0NV7g32LCPccvYc0lbWvys4d3uUUCS2B1N8PAf2+aekR8i1KbC3HO7Q==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1104 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1105 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1106 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1107 | "node": "&gt;=20.0.0" | Configuration field | Sets node to "&gt;=20.0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1108 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1109 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1110 | "node_modules/tinyexec": { | Configuration field | Sets node_modules/tinyexec to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1111 | "version": "1.3.1", | Configuration field | Sets version to "1.3.1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1112 | "resolved": "https://registry.npmjs.org/tinyexec/-/tinyexec-1.3.1.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/tinyexec/-/tinyexec-1.3.1.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1113 | "integrity": "sha512-GCvB3aoys96IuDFBMcTB46JOR6mdMtAToqwiW8JlWhsoh1mhHi/xn9ss/Dg7N555GiJyEt2qzoG/NHCwM6h1EA==", | Configuration field | Sets integrity to "sha512-GCvB3aoys96IuDFBMcTB46JOR6mdMtAToqwiW8JlWhsoh1mhHi/xn9ss/Dg7N555GiJyEt2qzoG/NHCwM6h1EA==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1114 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1115 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1116 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1117 | "node": "&gt;=18" | Configuration field | Sets node to "&gt;=18". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1118 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1119 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1120 | "node_modules/tinyglobby": { | Configuration field | Sets node_modules/tinyglobby to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1121 | "version": "0.2.17", | Configuration field | Sets version to "0.2.17",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1122 | "resolved": "https://registry.npmjs.org/tinyglobby/-/tinyglobby-0.2.17.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/tinyglobby/-/tinyglobby-0.2.17.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1123 | "integrity": "sha512-wXR/dYpcqKmfWpEdZjiKJOwCNFndD0DMnrW/cYjVGttEkBfVgcLFHoNrlj47mjOVic9yyNu65alsgF4NQyTa2g==", | Configuration field | Sets integrity to "sha512-wXR/dYpcqKmfWpEdZjiKJOwCNFndD0DMnrW/cYjVGttEkBfVgcLFHoNrlj47mjOVic9yyNu65alsgF4NQyTa2g==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1124 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1125 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1126 | "dependencies": { | Configuration field | Sets dependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1127 | "fdir": "^6.5.0", | Configuration field | Sets fdir to "^6.5.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1128 | "picomatch": "^4.0.4" | Configuration field | Sets picomatch to "^4.0.4". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1129 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1130 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1131 | "node": "&gt;=12.0.0" | Configuration field | Sets node to "&gt;=12.0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1132 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1133 | "funding": { | Configuration field | Sets funding to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1134 | "url": "https://github.com/sponsors/SuperchupuDev" | Configuration field | Sets url to "https://github.com/sponsors/SuperchupuDev". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1135 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1136 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1137 | "node_modules/typescript": { | Configuration field | Sets node_modules/typescript to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1138 | "version": "5.9.3", | Configuration field | Sets version to "5.9.3",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1139 | "resolved": "https://registry.npmjs.org/typescript/-/typescript-5.9.3.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/typescript/-/typescript-5.9.3.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1140 | "integrity": "sha512-jl1vZzPDinLr9eUt3J/t7V6FgNEw9QjvBPdysz9KfQDD41fQrC2Y4vKQdiaUpFT4bXlb1RHhLpp8wtm6M5TgSw==", | Configuration field | Sets integrity to "sha512-jl1vZzPDinLr9eUt3J/t7V6FgNEw9QjvBPdysz9KfQDD41fQrC2Y4vKQdiaUpFT4bXlb1RHhLpp8wtm6M5TgSw==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1141 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1142 | "license": "Apache-2.0", | Configuration field | Sets license to "Apache-2.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1143 | "bin": { | Configuration field | Sets bin to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1144 | "tsc": "bin/tsc", | Configuration field | Sets tsc to "bin/tsc",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1145 | "tsserver": "bin/tsserver" | Configuration field | Sets tsserver to "bin/tsserver". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1146 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1147 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1148 | "node": "&gt;=14.17" | Configuration field | Sets node to "&gt;=14.17". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1149 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1150 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1151 | "node_modules/undici-types": { | Configuration field | Sets node_modules/undici-types to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1152 | "version": "6.21.0", | Configuration field | Sets version to "6.21.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1153 | "resolved": "https://registry.npmjs.org/undici-types/-/undici-types-6.21.0.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/undici-types/-/undici-types-6.21.0.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1154 | "integrity": "sha512-iwDZqg0QAGrg9Rav5H4n0M64c3mkR59cJ6wQp+7C4nI0gsmExaedaYLNO44eT4AtBBwjbTiGPMlt2Md0T9H9JQ==", | Configuration field | Sets integrity to "sha512-iwDZqg0QAGrg9Rav5H4n0M64c3mkR59cJ6wQp+7C4nI0gsmExaedaYLNO44eT4AtBBwjbTiGPMlt2Md0T9H9JQ==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1155 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1156 | "license": "MIT" | Configuration field | Sets license to "MIT". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1157 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1158 | "node_modules/vite": { | Configuration field | Sets node_modules/vite to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1159 | "version": "8.3.0", | Configuration field | Sets version to "8.3.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1160 | "resolved": "https://registry.npmjs.org/vite/-/vite-8.3.0.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/vite/-/vite-8.3.0.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1161 | "integrity": "sha512-lhZBVvEHefgE+HQZC9O7EBJgCU/nVzFNl7vkS4RE0APtWLP02/8QVIkQtzBxPquh7lq5/78NHipTj7ODQ6XuyQ==", | Configuration field | Sets integrity to "sha512-lhZBVvEHefgE+HQZC9O7EBJgCU/nVzFNl7vkS4RE0APtWLP02/8QVIkQtzBxPquh7lq5/78NHipTj7ODQ6XuyQ==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1162 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1163 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1164 | "dependencies": { | Configuration field | Sets dependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1165 | "lightningcss": "^1.33.0", | Configuration field | Sets lightningcss to "^1.33.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1166 | "picomatch": "^4.0.7", | Configuration field | Sets picomatch to "^4.0.7",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1167 | "postcss": "^8.5.28", | Configuration field | Sets postcss to "^8.5.28",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1168 | "rolldown": "~1.2.6", | Configuration field | Sets rolldown to "~1.2.6",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1169 | "tinyglobby": "^0.2.17" | Configuration field | Sets tinyglobby to "^0.2.17". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1170 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1171 | "bin": { | Configuration field | Sets bin to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1172 | "vite": "bin/vite.js" | Configuration field | Sets vite to "bin/vite.js". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1173 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1174 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1175 | "node": "^20.19.0 \|\| &gt;=22.12.0" | Configuration field | Sets node to "^20.19.0 \|\| &gt;=22.12.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1176 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1177 | "funding": { | Configuration field | Sets funding to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1178 | "url": "https://github.com/vitejs/vite?sponsor=1" | Configuration field | Sets url to "https://github.com/vitejs/vite?sponsor=1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1179 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1180 | "optionalDependencies": { | Configuration field | Sets optionalDependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1181 | "fsevents": "~2.3.3" | Configuration field | Sets fsevents to "~2.3.3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1182 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1183 | "peerDependencies": { | Configuration field | Sets peerDependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1184 | "@types/node": "^20.19.0 \|\| &gt;=22.12.0", | Statement / continuation | Contributes "@types/node": "^20.19.0 \|\| &gt;=22.12.0", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1185 | "@vitejs/devtools": "^0.7.1", | Statement / continuation | Contributes "@vitejs/devtools": "^0.7.1", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1186 | "esbuild": "^0.27.0 \|\| ^0.28.0", | Configuration field | Sets esbuild to "^0.27.0 \|\| ^0.28.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1187 | "jiti": "&gt;=1.21.0", | Configuration field | Sets jiti to "&gt;=1.21.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1188 | "less": "^4.0.0", | Configuration field | Sets less to "^4.0.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1189 | "sass": "^1.70.0", | Configuration field | Sets sass to "^1.70.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1190 | "sass-embedded": "^1.70.0", | Configuration field | Sets sass-embedded to "^1.70.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1191 | "stylus": "&gt;=0.54.8", | Configuration field | Sets stylus to "&gt;=0.54.8",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1192 | "sugarss": "^5.0.0", | Configuration field | Sets sugarss to "^5.0.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1193 | "terser": "^5.16.0", | Configuration field | Sets terser to "^5.16.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1194 | "tsx": "^4.8.1", | Configuration field | Sets tsx to "^4.8.1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1195 | "yaml": "^2.4.2" | Configuration field | Sets yaml to "^2.4.2". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1196 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1197 | "peerDependenciesMeta": { | Configuration field | Sets peerDependenciesMeta to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1198 | "@types/node": { | Statement / continuation | Contributes "@types/node": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1199 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1200 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1201 | "@vitejs/devtools": { | Statement / continuation | Contributes "@vitejs/devtools": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1202 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1203 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1204 | "esbuild": { | Configuration field | Sets esbuild to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1205 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1206 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1207 | "jiti": { | Configuration field | Sets jiti to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1208 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1209 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1210 | "less": { | Configuration field | Sets less to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1211 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1212 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1213 | "sass": { | Configuration field | Sets sass to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1214 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1215 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1216 | "sass-embedded": { | Configuration field | Sets sass-embedded to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1217 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1218 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1219 | "stylus": { | Configuration field | Sets stylus to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1220 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1221 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1222 | "sugarss": { | Configuration field | Sets sugarss to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1223 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1224 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1225 | "terser": { | Configuration field | Sets terser to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1226 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1227 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1228 | "tsx": { | Configuration field | Sets tsx to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1229 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1230 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1231 | "yaml": { | Configuration field | Sets yaml to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1232 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1233 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1234 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1235 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1236 | "node_modules/vitest": { | Configuration field | Sets node_modules/vitest to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1237 | "version": "5.0.3", | Configuration field | Sets version to "5.0.3",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1238 | "resolved": "https://registry.npmjs.org/vitest/-/vitest-5.0.3.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/vitest/-/vitest-5.0.3.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1239 | "integrity": "sha512-xMw97S3rjdtj5dkVat7jCsqWBpvchs3RlpQctUqwJD0KkERk40vz2fJ77lDwW/Vzh/pk18eItYAzkodhSes3jQ==", | Configuration field | Sets integrity to "sha512-xMw97S3rjdtj5dkVat7jCsqWBpvchs3RlpQctUqwJD0KkERk40vz2fJ77lDwW/Vzh/pk18eItYAzkodhSes3jQ==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1240 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1241 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1242 | "dependencies": { | Configuration field | Sets dependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1243 | "@types/chai": "^5.2.2", | Statement / continuation | Contributes "@types/chai": "^5.2.2", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1244 | "@vitest/mocker": "5.0.3", | Statement / continuation | Contributes "@vitest/mocker": "5.0.3", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1245 | "chai": "^6.2.2", | Configuration field | Sets chai to "^6.2.2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1246 | "es-module-lexer": "^2.3.2", | Configuration field | Sets es-module-lexer to "^2.3.2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1247 | "expect-type": "^1.4.0", | Configuration field | Sets expect-type to "^1.4.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1248 | "magic-string": "^1.2.3", | Configuration field | Sets magic-string to "^1.2.3",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1249 | "obug": "^2.1.4", | Configuration field | Sets obug to "^2.1.4",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1250 | "picomatch": "^4.0.7", | Configuration field | Sets picomatch to "^4.0.7",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1251 | "std-env": "^4.2.0", | Configuration field | Sets std-env to "^4.2.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1252 | "tinybench": "^6.1.4", | Configuration field | Sets tinybench to "^6.1.4",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1253 | "tinyexec": "^1.3.0", | Configuration field | Sets tinyexec to "^1.3.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1254 | "tinyglobby": "^0.2.17", | Configuration field | Sets tinyglobby to "^0.2.17",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1255 | "why-is-node-running": "3.2.1" | Configuration field | Sets why-is-node-running to "3.2.1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1256 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1257 | "bin": { | Configuration field | Sets bin to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1258 | "vitest": "vitest.mjs" | Configuration field | Sets vitest to "vitest.mjs". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1259 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1260 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1261 | "node": "^22.12.0 \|\| ^24.0.0 \|\| &gt;=26.0.0" | Configuration field | Sets node to "^22.12.0 \|\| ^24.0.0 \|\| &gt;=26.0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1262 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1263 | "funding": { | Configuration field | Sets funding to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1264 | "url": "https://opencollective.com/vitest" | Configuration field | Sets url to "https://opencollective.com/vitest". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1265 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1266 | "peerDependencies": { | Configuration field | Sets peerDependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1267 | "@edge-runtime/vm": "*", | Statement / continuation | Contributes "@edge-runtime/vm": "*", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1268 | "@opentelemetry/api": "^1.9.0", | Statement / continuation | Contributes "@opentelemetry/api": "^1.9.0", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1269 | "@types/node": "^22.0.0 \|\| &gt;=24.0.0", | Statement / continuation | Contributes "@types/node": "^22.0.0 \|\| &gt;=24.0.0", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1270 | "@vitest/browser-playwright": "5.0.3", | Statement / continuation | Contributes "@vitest/browser-playwright": "5.0.3", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1271 | "@vitest/browser-preview": "5.0.3", | Statement / continuation | Contributes "@vitest/browser-preview": "5.0.3", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1272 | "@vitest/browser-webdriverio": "^5.0.0-beta.5 \|\| &gt;=5.0.0", | Statement / continuation | Contributes "@vitest/browser-webdriverio": "^5.0.0-beta.5 \|\| &gt;=5.0.0", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1273 | "@vitest/coverage-istanbul": "5.0.3", | Statement / continuation | Contributes "@vitest/coverage-istanbul": "5.0.3", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1274 | "@vitest/coverage-v8": "5.0.3", | Statement / continuation | Contributes "@vitest/coverage-v8": "5.0.3", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1275 | "@vitest/ui": "5.0.3", | Statement / continuation | Contributes "@vitest/ui": "5.0.3", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1276 | "happy-dom": "*", | Configuration field | Sets happy-dom to "*",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1277 | "jsdom": "*", | Configuration field | Sets jsdom to "*",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1278 | "vite": "^6.4.0 \|\| ^7.0.0 \|\| ^8.0.0" | Configuration field | Sets vite to "^6.4.0 \|\| ^7.0.0 \|\| ^8.0.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1279 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1280 | "peerDependenciesMeta": { | Configuration field | Sets peerDependenciesMeta to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1281 | "@edge-runtime/vm": { | Statement / continuation | Contributes "@edge-runtime/vm": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1282 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1283 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1284 | "@opentelemetry/api": { | Statement / continuation | Contributes "@opentelemetry/api": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1285 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1286 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1287 | "@types/node": { | Statement / continuation | Contributes "@types/node": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1288 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1289 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1290 | "@vitest/browser-playwright": { | Statement / continuation | Contributes "@vitest/browser-playwright": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1291 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1292 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1293 | "@vitest/browser-preview": { | Statement / continuation | Contributes "@vitest/browser-preview": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1294 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1295 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1296 | "@vitest/browser-webdriverio": { | Statement / continuation | Contributes "@vitest/browser-webdriverio": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1297 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1298 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1299 | "@vitest/coverage-istanbul": { | Statement / continuation | Contributes "@vitest/coverage-istanbul": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1300 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1301 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1302 | "@vitest/coverage-v8": { | Statement / continuation | Contributes "@vitest/coverage-v8": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1303 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1304 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1305 | "@vitest/ui": { | Statement / continuation | Contributes "@vitest/ui": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1306 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1307 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1308 | "happy-dom": { | Configuration field | Sets happy-dom to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1309 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1310 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1311 | "jsdom": { | Configuration field | Sets jsdom to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1312 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1313 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1314 | "vite": { | Configuration field | Sets vite to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1315 | "optional": false | Configuration field | Sets optional to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1316 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1317 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1318 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1319 | "node_modules/why-is-node-running": { | Configuration field | Sets node_modules/why-is-node-running to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1320 | "version": "3.2.1", | Configuration field | Sets version to "3.2.1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1321 | "resolved": "https://registry.npmjs.org/why-is-node-running/-/why-is-node-running-3.2.1.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/why-is-node-running/-/why-is-node-running-3.2.1.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1322 | "integrity": "sha512-Tb2FUhB4vUsGQlfSquQLYkApkuPAFQXGFzxWKHHumVz2dK+X1RUm/HnID4+TfIGYJ1kTcwOaCk/buYCEJr6YjQ==", | Configuration field | Sets integrity to "sha512-Tb2FUhB4vUsGQlfSquQLYkApkuPAFQXGFzxWKHHumVz2dK+X1RUm/HnID4+TfIGYJ1kTcwOaCk/buYCEJr6YjQ==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1323 | "dev": true, | Configuration field | Sets dev to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1324 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1325 | "bin": { | Configuration field | Sets bin to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1326 | "why-is-node-running": "cli.js" | Configuration field | Sets why-is-node-running to "cli.js". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1327 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1328 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1329 | "node": "&gt;=20.11" | Configuration field | Sets node to "&gt;=20.11". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1330 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1331 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1332 | "node_modules/zustand": { | Configuration field | Sets node_modules/zustand to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1333 | "version": "5.0.15", | Configuration field | Sets version to "5.0.15",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1334 | "resolved": "https://registry.npmjs.org/zustand/-/zustand-5.0.15.tgz", | Configuration field | Sets resolved to "https://registry.npmjs.org/zustand/-/zustand-5.0.15.tgz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1335 | "integrity": "sha512-MpSEjRiBkA9crSYeOUH32rJC7SVqAbm0Fqcqge/bUi2PPoLcBWKOsG+C8mevmpr8TwXHBVkChbbJiyvkE+i/3A==", | Configuration field | Sets integrity to "sha512-MpSEjRiBkA9crSYeOUH32rJC7SVqAbm0Fqcqge/bUi2PPoLcBWKOsG+C8mevmpr8TwXHBVkChbbJiyvkE+i/3A==",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1336 | "license": "MIT", | Configuration field | Sets license to "MIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1337 | "engines": { | Configuration field | Sets engines to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1338 | "node": "&gt;=12.20.0" | Configuration field | Sets node to "&gt;=12.20.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1339 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1340 | "peerDependencies": { | Configuration field | Sets peerDependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1341 | "@types/react": "&gt;=18.0.0", | Statement / continuation | Contributes "@types/react": "&gt;=18.0.0", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1342 | "immer": "&gt;=9.0.6", | Configuration field | Sets immer to "&gt;=9.0.6",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1343 | "react": "&gt;=18.0.0", | Configuration field | Sets react to "&gt;=18.0.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1344 | "use-sync-external-store": "&gt;=1.2.0" | Configuration field | Sets use-sync-external-store to "&gt;=1.2.0". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1345 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1346 | "peerDependenciesMeta": { | Configuration field | Sets peerDependenciesMeta to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1347 | "@types/react": { | Statement / continuation | Contributes "@types/react": { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 1348 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1349 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1350 | "immer": { | Configuration field | Sets immer to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1351 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1352 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1353 | "react": { | Configuration field | Sets react to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1354 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1355 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1356 | "use-sync-external-store": { | Configuration field | Sets use-sync-external-store to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1357 | "optional": true | Configuration field | Sets optional to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1358 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1359 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1360 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1361 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1362 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-22b3b2d3364a35"></a>

#### 10.444 Booster_T2/dashboard/frontend/package.json

- Package and format — · json · browser / Node.js build. 31 lines.
- Role package — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "name": "booster-t2-dashboard",
    3    "private": true,
    4    "version": "0.1.0",
    5    "type": "module",
    6    "scripts": {
    7      "dev": "vite",
    8      "build": "tsc -b && vite build",
    9      "preview": "vite preview",
   10      "typecheck": "tsc -b",
   11      "test": "vitest run"
   12    },
   13    "dependencies": {
   14      "@fontsource-variable/inter": "^5.3.0",
   15      "@fontsource-variable/jetbrains-mono": "^5.3.0",
   16      "lucide-react": "^1.50.0",
   17      "react": "^19.3.0",
   18      "react-dom": "^19.3.0",
   19      "react-router-dom": "^7.18.4",
   20      "zustand": "^5.0.15"
   21    },
   22    "devDependencies": {
   23      "@types/node": "^22.20.5",
   24      "@types/react": "^19.3.0",
   25      "@types/react-dom": "^19.3.0",
   26      "@vitejs/plugin-react": "^6.1.1",
   27      "typescript": "~5.9.3",
   28      "vite": "^8.3.0",
   29      "vitest": "^5.0.3"
   30    }
   31  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "name": "booster-t2-dashboard", | Configuration field | Sets name to "booster-t2-dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "private": true, | Configuration field | Sets private to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "version": "0.1.0", | Configuration field | Sets version to "0.1.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "type": "module", | Configuration field | Sets type to "module",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "scripts": { | Configuration field | Sets scripts to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "dev": "vite", | Configuration field | Sets dev to "vite",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "build": "tsc -b && vite build", | Configuration field | Sets build to "tsc -b && vite build",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "preview": "vite preview", | Configuration field | Sets preview to "vite preview",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "typecheck": "tsc -b", | Configuration field | Sets typecheck to "tsc -b",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "test": "vitest run" | Configuration field | Sets test to "vitest run". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | "dependencies": { | Configuration field | Sets dependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "@fontsource-variable/inter": "^5.3.0", | Statement / continuation | Contributes "@fontsource-variable/inter": "^5.3.0", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | "@fontsource-variable/jetbrains-mono": "^5.3.0", | Statement / continuation | Contributes "@fontsource-variable/jetbrains-mono": "^5.3.0", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | "lucide-react": "^1.50.0", | Configuration field | Sets lucide-react to "^1.50.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "react": "^19.3.0", | Configuration field | Sets react to "^19.3.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | "react-dom": "^19.3.0", | Configuration field | Sets react-dom to "^19.3.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | "react-router-dom": "^7.18.4", | Configuration field | Sets react-router-dom to "^7.18.4",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | "zustand": "^5.0.15" | Configuration field | Sets zustand to "^5.0.15". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | "devDependencies": { | Configuration field | Sets devDependencies to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "@types/node": "^22.20.5", | Statement / continuation | Contributes "@types/node": "^22.20.5", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | "@types/react": "^19.3.0", | Statement / continuation | Contributes "@types/react": "^19.3.0", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | "@types/react-dom": "^19.3.0", | Statement / continuation | Contributes "@types/react-dom": "^19.3.0", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | "@vitejs/plugin-react": "^6.1.1", | Statement / continuation | Contributes "@vitejs/plugin-react": "^6.1.1", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | "typescript": "~5.9.3", | Configuration field | Sets typescript to "~5.9.3",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | "vite": "^8.3.0", | Configuration field | Sets vite to "^8.3.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "vitest": "^5.0.3" | Configuration field | Sets vitest to "^5.0.3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-6976236cf030bb"></a>

#### 10.445 Booster_T2/dashboard/frontend/src/app/App.tsx

- Package and format — · tsx · browser / Node.js build. 38 lines.
- Role App — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import { useEffect } from "react";
    2  import { BrowserRouter, Navigate, Route, Routes } from "react-router-dom";
    3  import { useTelemetryConnection } from "@/hooks/useTelemetryConnection";
    4  import { DashboardLayout } from "@/layouts/DashboardLayout";
    5  import { PlaceholderPage } from "@/pages/PlaceholderPage";
    6  import { startHealthPolling } from "@/stores/healthStore";
    7  import { useRobotStore } from "@/stores/robotStore";
    8  import { HOME_PATH, PAGES } from "./routes";
    9  
   10  export function App() {
   11    useTelemetryConnection();
   12    // Robot registry: loaded once for the whole app (StrictMode runs effects twice).
   13    useEffect(() => {
   14      const { status, load } = useRobotStore.getState();
   15      if (status === "idle") void load();
   16    }, []);
   17    // Global health/status (Stage 11): one poller for the whole app.
   18    useEffect(() => startHealthPolling(), []);
   19    return (
   20      <BrowserRouter>
   21        <Routes>
   22          <Route element={<DashboardLayout />}>
   23            {PAGES.map((page) => {
   24              const Page = page.component;
   25              return (
   26                <Route
   27                  key={page.path}
   28                  path={page.path}
   29                  element={Page ? <Page /> : <PlaceholderPage page={page} />}
   30                />
   31              );
   32            })}
   33            <Route path="*" element={<Navigate to={HOME_PATH} replace />} />
   34          </Route>
   35        </Routes>
   36      </BrowserRouter>
   37    );
   38  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import { useEffect } from "react"; | Statement / continuation | Contributes import { useEffect } from "react"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import { BrowserRouter, Navigate, Route, Routes } from "react-router-dom"; | Statement / continuation | Contributes import { BrowserRouter, Navigate, Route, Routes } from "react-router-dom"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | import { useTelemetryConnection } from "@/hooks/useTelemetryConnection"; | Statement / continuation | Contributes import { useTelemetryConnection } from "@/hooks/useTelemetryConnection"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | import { DashboardLayout } from "@/layouts/DashboardLayout"; | Statement / continuation | Contributes import { DashboardLayout } from "@/layouts/DashboardLayout"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | import { PlaceholderPage } from "@/pages/PlaceholderPage"; | Statement / continuation | Contributes import { PlaceholderPage } from "@/pages/PlaceholderPage"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | import { startHealthPolling } from "@/stores/healthStore"; | Statement / continuation | Contributes import { startHealthPolling } from "@/stores/healthStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | import { useRobotStore } from "@/stores/robotStore"; | Statement / continuation | Contributes import { useRobotStore } from "@/stores/robotStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | import { HOME_PATH, PAGES } from "./routes"; | Statement / continuation | Contributes import { HOME_PATH, PAGES } from "./routes"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | export function App() { | Type, namespace or function declaration | Introduces export function App() {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 11 | useTelemetryConnection(); | Call, signature or argument list | Uses useTelemetryConnection in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useTelemetryConnection |
| 12 | // Robot registry: loaded once for the whole app (StrictMode runs effects twice). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | useEffect(() =&gt; { | Call, signature or argument list | Uses useEffect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useEffect |
| 14 | const { status, load } = useRobotStore.getState(); | Assignment / declaration | Sets or initializes state with const { status, load } = useRobotStore.getState();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | if (status === "idle") void load(); | Branch, loop or handler | Controls the following block with if (status === "idle") void load();. | Can change which calls and state updates execute. | Enclosing implementation |
| 16 | }, []); | Statement / continuation | Contributes }, []); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | // Global health/status (Stage 11): one poller for the whole app. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 | useEffect(() =&gt; startHealthPolling(), []); | Call, signature or argument list | Uses useEffect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useEffect |
| 19 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 20 | &lt;BrowserRouter&gt; | JSX or markup | Contributes &lt;BrowserRouter&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 21 | &lt;Routes&gt; | JSX or markup | Contributes &lt;Routes&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 22 | &lt;Route element={&lt;DashboardLayout /&gt;}&gt; | Assignment / declaration | Sets or initializes state with &lt;Route element={&lt;DashboardLayout /&gt;}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | {PAGES.map((page) =&gt; { | Call, signature or argument list | Uses PAGES.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | PAGES.map |
| 24 | const Page = page.component; | Assignment / declaration | Sets or initializes state with const Page = page.component;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 26 | &lt;Route | JSX or markup | Contributes &lt;Route to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 27 | key={page.path} | Assignment / declaration | Sets or initializes state with key={page.path}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 | path={page.path} | Assignment / declaration | Sets or initializes state with path={page.path}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 | element={Page ? &lt;Page /&gt; : &lt;PlaceholderPage page={page} /&gt;} | Assignment / declaration | Sets or initializes state with element={Page ? &lt;Page /&gt; : &lt;PlaceholderPage page={page} /&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | })} | Statement / continuation | Contributes })} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | &lt;Route path="*" element={&lt;Navigate to={HOME_PATH} replace /&gt;} /&gt; | Assignment / declaration | Sets or initializes state with &lt;Route path="*" element={&lt;Navigate to={HOME_PATH} replace /&gt;} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | &lt;/Route&gt; | JSX or markup | Contributes &lt;/Route&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 | &lt;/Routes&gt; | JSX or markup | Contributes &lt;/Routes&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 36 | &lt;/BrowserRouter&gt; | JSX or markup | Contributes &lt;/BrowserRouter&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 37 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-3f1740eee81f12"></a>

#### 10.446 Booster_T2/dashboard/frontend/src/app/routes.test.ts

- Package and format — · typescript · browser / Node.js build. 27 lines.
- Role routes.test — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  import { describe, expect, it } from "vitest";
    2  import { APP_TITLE, documentTitle, HOME_PATH, pageForPath, PAGES } from "./routes";
    3  
    4  describe("page registry", () => {
    5    it("lists the pages in order", () => {
    6      expect(PAGES.map((p) => p.label)).toEqual([
    7        "Teleop", "Motions", "Sensors", "Safety", "Perception", "Faces",
    8        "Navigation", "Simulation", "Manipulation", "AI", "Replay", "Logs", "Settings",
    9      ]);
   10    });
   11  
   12    it("has no Overview tab and lands on the first page instead", () => {
   13      expect(pageForPath("/overview")).toBeUndefined();
   14      expect(HOME_PATH).toBe("/teleop");
   15    });
   16  
   17    it("finds a page by path, ignoring a trailing slash", () => {
   18      expect(pageForPath("/teleop")?.label).toBe("Teleop");
   19      expect(pageForPath("/teleop/")?.label).toBe("Teleop");
   20      expect(pageForPath("/nope")).toBeUndefined();
   21    });
   22  
   23    it("names the browser tab after the page", () => {
   24      expect(documentTitle("/sensors")).toBe(`Sensors · ${APP_TITLE}`);
   25      expect(documentTitle("/unknown")).toBe(APP_TITLE);
   26    });
   27  });
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import { describe, expect, it } from "vitest"; | Statement / continuation | Contributes import { describe, expect, it } from "vitest"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import { APP_TITLE, documentTitle, HOME_PATH, pageForPath, PAGES } from "./routes"; | Statement / continuation | Contributes import { APP_TITLE, documentTitle, HOME_PATH, pageForPath, PAGES } from "./routes"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | describe("page registry", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 5 | it("lists the pages in order", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 6 | expect(PAGES.map((p) =&gt; p.label)).toEqual([ | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 7 | "Teleop", "Motions", "Sensors", "Safety", "Perception", "Faces", | Statement / continuation | Contributes "Teleop", "Motions", "Sensors", "Safety", "Perception", "Faces", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | "Navigation", "Simulation", "Manipulation", "AI", "Replay", "Logs", "Settings", | Statement / continuation | Contributes "Navigation", "Simulation", "Manipulation", "AI", "Replay", "Logs", "Settings", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | ]); | Statement / continuation | Contributes ]); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | it("has no Overview tab and lands on the first page instead", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 13 | expect(pageForPath("/overview")).toBeUndefined(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 14 | expect(HOME_PATH).toBe("/teleop"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 15 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | it("finds a page by path, ignoring a trailing slash", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 18 | expect(pageForPath("/teleop")?.label).toBe("Teleop"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 19 | expect(pageForPath("/teleop/")?.label).toBe("Teleop"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 20 | expect(pageForPath("/nope")).toBeUndefined(); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 21 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | it("names the browser tab after the page", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 24 | expect(documentTitle("/sensors")).toBe(`Sensors · ${APP_TITLE}`); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 25 | expect(documentTitle("/unknown")).toBe(APP_TITLE); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 26 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-34a16074ce51fe"></a>

#### 10.447 Booster_T2/dashboard/frontend/src/app/routes.tsx

- Package and format — · tsx · browser / Node.js build. 152 lines.
- Role routes — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  /**
    2   * Page registry: the single place to add a dashboard module.
    3   *
    4   * A new module (e.g. RealSense, person following) adds one entry here with its
    5   * page component; the top-bar tabs and router pick it up automatically. Pages with
    6   * `planned` but no `component` render a consistent placeholder.
    7   */
    8  import type { ComponentType } from "react";
    9  import type { IconName } from "@/components/Icon";
   10  import { AiPage } from "@/pages/AiPage";
   11  import { FacesPage } from "@/pages/FacesPage";
   12  import { ManipulationPage } from "@/pages/ManipulationPage";
   13  import { MotionsPage } from "@/pages/MotionsPage";
   14  import { NavigationPage } from "@/pages/NavigationPage";
   15  import { PerceptionPage } from "@/pages/PerceptionPage";
   16  import { SafetyPage } from "@/pages/SafetyPage";
   17  import { SensorsPage } from "@/pages/SensorsPage";
   18  import { LogsPage } from "@/pages/LogsPage";
   19  import { ReplayPage } from "@/pages/ReplayPage";
   20  import { SettingsPage } from "@/pages/SettingsPage";
   21  import { SimulationPage } from "@/pages/SimulationPage";
   22  import { TeleopPage } from "@/pages/TeleopPage";
   23  
   24  export interface PageDefinition {
   25    path: string;
   26    label: string;
   27    /** Longer name for the top-bar tab and title; defaults to `label`. */
   28    title?: string;
   29    icon: IconName;
   30    description: string;
   31    component?: ComponentType;
   32    /** Planned capabilities listed on the placeholder page. */
   33    planned?: string[];
   34  }
   35  
   36  export const PAGES: PageDefinition[] = [
   37    {
   38      path: "/teleop",
   39      label: "Teleop",
   40      title: "Teleoperation",
   41      icon: "teleop",
   42      description: "Keyboard teleoperation through the ROS 2 teleop core (dry-run)",
   43      component: TeleopPage,
   44    },
   45    {
   46      path: "/motions",
   47      label: "Motions",
   48      icon: "motions",
   49      description: "Booster T2 built-in actions and postures (dry-run validation)",
   50      component: MotionsPage,
   51    },
   52    {
   53      path: "/sensors",
   54      label: "Sensors",
   55      icon: "sensors",
   56      description: "IMU, joints, temperatures, odometry and sensor availability (read-only)",
   57      component: SensorsPage,
   58    },
   59    {
   60      path: "/safety",
   61      label: "Safety",
   62      icon: "safety",
   63      description: "Command permission, physical execution policy, acceptance and reported safety state (observation only)",
   64      component: SafetyPage,
   65    },
   66    {
   67      path: "/perception",
   68      label: "Perception",
   69      icon: "perception",
   70      description: "Object detection, face names, pose skeletons and obstacles on the robot's cameras; only the checked functions run",
   71      component: PerceptionPage,
   72    },
   73    {
   74      path: "/faces",
   75      label: "Faces",
   76      icon: "face",
   77      description: "Known people of face recognition: unknown faces saved as Person N, renamed, merged or deleted here",
   78      component: FacesPage,
   79    },
   80    {
   81      path: "/navigation",
   82      label: "Navigation",
   83      icon: "navigation",
   84      description: "RTAB-Map mapping with the head depth camera and IMU: start, stop, save and continue maps",
   85      component: NavigationPage,
   86    },
   87    {
   88      path: "/simulation",
   89      label: "Simulation",
   90      icon: "camera",
   91      description: "Live Gazebo and RViz views of the Booster T2 corridor",
   92      component: SimulationPage,
   93    },
   94    {
   95      path: "/manipulation",
   96      label: "Manipulation",
   97      icon: "manipulation",
   98      description: "Arm joint state and end-effector dry-run requests; grasping not integrated yet",
   99      component: ManipulationPage,
  100    },
  101    {
  102      path: "/ai",
  103      label: "AI",
  104      icon: "ai",
  105      description: "Robot AI conversation (read-only); LLM, vision and planning not integrated yet",
  106      component: AiPage,
  107    },
  108    {
  109      path: "/replay",
  110      label: "Replay",
  111      icon: "replay",
  112      description: "Recorded sessions played back on screen (Section 30/31 recordings and dashboard sessions)",
  113      component: ReplayPage,
  114    },
  115    {
  116      path: "/logs",
  117      label: "Logs",
  118      icon: "logs",
  119      description: "Dashboard events, commands and audit of every robot (structured, redacted, bounded)",
  120      component: LogsPage,
  121    },
  122    {
  123      path: "/settings",
  124      label: "Settings",
  125      icon: "settings",
  126      description: "Effective configuration (read-only) and UI theme",
  127      component: SettingsPage,
  128    },
  129  ];
  130  
  131  /** Where the root path and unknown paths land: the first registered page. */
  132  export const HOME_PATH = PAGES[0]!.path;
  133  
  134  /** Product name shown in the browser tab (index.html uses the same). */
  135  export const APP_TITLE = "Humanoid Robot Control Center";
  136  
  137  /** The registered page for a route path, or undefined (unknown paths redirect). */
  138  export function pageForPath(pathname: string): PageDefinition | undefined {
  139    const path = pathname.replace(/\/+$/, "") || "/";
  140    return PAGES.find((page) => page.path === path);
  141  }
  142  
  143  /** The name shown in the top-bar tab and title. */
  144  export function pageTitle(page: PageDefinition): string {
  145    return page.title ?? page.label;
  146  }
  147  
  148  /** Browser tab title for a route: "Teleop · Humanoid Robot Control Center". */
  149  export function documentTitle(pathname: string): string {
  150    const page = pageForPath(pathname);
  151    return page ? `${page.label} · ${APP_TITLE}` : APP_TITLE;
  152  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Page registry: the single place to add a dashboard module. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | * A new module (e.g. RealSense, person following) adds one entry here with its | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | * page component; the top-bar tabs and router pick it up automatically. Pages with | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | * `planned` but no `component` render a consistent placeholder. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | import type { ComponentType } from "react"; | Statement / continuation | Contributes import type { ComponentType } from "react"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | import type { IconName } from "@/components/Icon"; | Statement / continuation | Contributes import type { IconName } from "@/components/Icon"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | import { AiPage } from "@/pages/AiPage"; | Statement / continuation | Contributes import { AiPage } from "@/pages/AiPage"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | import { FacesPage } from "@/pages/FacesPage"; | Statement / continuation | Contributes import { FacesPage } from "@/pages/FacesPage"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | import { ManipulationPage } from "@/pages/ManipulationPage"; | Statement / continuation | Contributes import { ManipulationPage } from "@/pages/ManipulationPage"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | import { MotionsPage } from "@/pages/MotionsPage"; | Statement / continuation | Contributes import { MotionsPage } from "@/pages/MotionsPage"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | import { NavigationPage } from "@/pages/NavigationPage"; | Statement / continuation | Contributes import { NavigationPage } from "@/pages/NavigationPage"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | import { PerceptionPage } from "@/pages/PerceptionPage"; | Statement / continuation | Contributes import { PerceptionPage } from "@/pages/PerceptionPage"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | import { SafetyPage } from "@/pages/SafetyPage"; | Statement / continuation | Contributes import { SafetyPage } from "@/pages/SafetyPage"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | import { SensorsPage } from "@/pages/SensorsPage"; | Statement / continuation | Contributes import { SensorsPage } from "@/pages/SensorsPage"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | import { LogsPage } from "@/pages/LogsPage"; | Statement / continuation | Contributes import { LogsPage } from "@/pages/LogsPage"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | import { ReplayPage } from "@/pages/ReplayPage"; | Statement / continuation | Contributes import { ReplayPage } from "@/pages/ReplayPage"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | import { SettingsPage } from "@/pages/SettingsPage"; | Statement / continuation | Contributes import { SettingsPage } from "@/pages/SettingsPage"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | import { SimulationPage } from "@/pages/SimulationPage"; | Statement / continuation | Contributes import { SimulationPage } from "@/pages/SimulationPage"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | import { TeleopPage } from "@/pages/TeleopPage"; | Statement / continuation | Contributes import { TeleopPage } from "@/pages/TeleopPage"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | export interface PageDefinition { | Statement / continuation | Contributes export interface PageDefinition { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | path: string; | Statement / continuation | Contributes path: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | /** Longer name for the top-bar tab and title; defaults to `label`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 28 | title?: string; | Statement / continuation | Contributes title?: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | icon: IconName; | Statement / continuation | Contributes icon: IconName; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | description: string; | Statement / continuation | Contributes description: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | component?: ComponentType; | Statement / continuation | Contributes component?: ComponentType; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | /** Planned capabilities listed on the placeholder page. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 33 | planned?: string[]; | Statement / continuation | Contributes planned?: string[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | export const PAGES: PageDefinition[] = [ | Assignment / declaration | Sets or initializes state with export const PAGES: PageDefinition[] = [. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | path: "/teleop", | Statement / continuation | Contributes path: "/teleop", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | label: "Teleop", | Statement / continuation | Contributes label: "Teleop", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | title: "Teleoperation", | Statement / continuation | Contributes title: "Teleoperation", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | icon: "teleop", | Statement / continuation | Contributes icon: "teleop", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | description: "Keyboard teleoperation through the ROS 2 teleop core (dry-run)", | Call, signature or argument list | Uses core in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | core |
| 43 | component: TeleopPage, | Statement / continuation | Contributes component: TeleopPage, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 | path: "/motions", | Statement / continuation | Contributes path: "/motions", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | label: "Motions", | Statement / continuation | Contributes label: "Motions", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | icon: "motions", | Statement / continuation | Contributes icon: "motions", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | description: "Booster T2 built-in actions and postures (dry-run validation)", | Call, signature or argument list | Uses postures in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | postures |
| 50 | component: MotionsPage, | Statement / continuation | Contributes component: MotionsPage, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | path: "/sensors", | Statement / continuation | Contributes path: "/sensors", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | label: "Sensors", | Statement / continuation | Contributes label: "Sensors", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | icon: "sensors", | Statement / continuation | Contributes icon: "sensors", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | description: "IMU, joints, temperatures, odometry and sensor availability (read-only)", | Call, signature or argument list | Uses availability in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | availability |
| 57 | component: SensorsPage, | Statement / continuation | Contributes component: SensorsPage, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | path: "/safety", | Statement / continuation | Contributes path: "/safety", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | label: "Safety", | Statement / continuation | Contributes label: "Safety", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | icon: "safety", | Statement / continuation | Contributes icon: "safety", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | description: "Command permission, physical execution policy, acceptance and reported safety state (observation only)", | Call, signature or argument list | Uses state in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | state |
| 64 | component: SafetyPage, | Statement / continuation | Contributes component: SafetyPage, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | path: "/perception", | Statement / continuation | Contributes path: "/perception", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | label: "Perception", | Statement / continuation | Contributes label: "Perception", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | icon: "perception", | Statement / continuation | Contributes icon: "perception", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | description: "Object detection, face names, pose skeletons and obstacles on the robot's cameras; only the checked functions run", | Statement / continuation | Contributes description: "Object detection, face names, pose skeletons and obstacles on the robot's cameras; only the checked functions run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | component: PerceptionPage, | Statement / continuation | Contributes component: PerceptionPage, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 | path: "/faces", | Statement / continuation | Contributes path: "/faces", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | label: "Faces", | Statement / continuation | Contributes label: "Faces", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | icon: "face", | Statement / continuation | Contributes icon: "face", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | description: "Known people of face recognition: unknown faces saved as Person N, renamed, merged or deleted here", | Statement / continuation | Contributes description: "Known people of face recognition: unknown faces saved as Person N, renamed, merged or deleted here", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | component: FacesPage, | Statement / continuation | Contributes component: FacesPage, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | path: "/navigation", | Statement / continuation | Contributes path: "/navigation", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | label: "Navigation", | Statement / continuation | Contributes label: "Navigation", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | icon: "navigation", | Statement / continuation | Contributes icon: "navigation", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | description: "RTAB-Map mapping with the head depth camera and IMU: start, stop, save and continue maps", | Statement / continuation | Contributes description: "RTAB-Map mapping with the head depth camera and IMU: start, stop, save and continue maps", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | component: NavigationPage, | Statement / continuation | Contributes component: NavigationPage, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 | path: "/simulation", | Statement / continuation | Contributes path: "/simulation", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | label: "Simulation", | Statement / continuation | Contributes label: "Simulation", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | icon: "camera", | Statement / continuation | Contributes icon: "camera", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | description: "Live Gazebo and RViz views of the Booster T2 corridor", | Statement / continuation | Contributes description: "Live Gazebo and RViz views of the Booster T2 corridor", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | component: SimulationPage, | Statement / continuation | Contributes component: SimulationPage, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | path: "/manipulation", | Statement / continuation | Contributes path: "/manipulation", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | label: "Manipulation", | Statement / continuation | Contributes label: "Manipulation", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | icon: "manipulation", | Statement / continuation | Contributes icon: "manipulation", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | description: "Arm joint state and end-effector dry-run requests; grasping not integrated yet", | Statement / continuation | Contributes description: "Arm joint state and end-effector dry-run requests; grasping not integrated yet", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | component: ManipulationPage, | Statement / continuation | Contributes component: ManipulationPage, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 101 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 | path: "/ai", | Statement / continuation | Contributes path: "/ai", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | label: "AI", | Statement / continuation | Contributes label: "AI", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | icon: "ai", | Statement / continuation | Contributes icon: "ai", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | description: "Robot AI conversation (read-only); LLM, vision and planning not integrated yet", | Call, signature or argument list | Uses conversation in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | conversation |
| 106 | component: AiPage, | Statement / continuation | Contributes component: AiPage, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 109 | path: "/replay", | Statement / continuation | Contributes path: "/replay", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | label: "Replay", | Statement / continuation | Contributes label: "Replay", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | icon: "replay", | Statement / continuation | Contributes icon: "replay", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | description: "Recorded sessions played back on screen (Section 30/31 recordings and dashboard sessions)", | Call, signature or argument list | Uses screen in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | screen |
| 113 | component: ReplayPage, | Statement / continuation | Contributes component: ReplayPage, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 116 | path: "/logs", | Statement / continuation | Contributes path: "/logs", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | label: "Logs", | Statement / continuation | Contributes label: "Logs", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | icon: "logs", | Statement / continuation | Contributes icon: "logs", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | description: "Dashboard events, commands and audit of every robot (structured, redacted, bounded)", | Call, signature or argument list | Uses robot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | robot |
| 120 | component: LogsPage, | Statement / continuation | Contributes component: LogsPage, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 123 | path: "/settings", | Statement / continuation | Contributes path: "/settings", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | label: "Settings", | Statement / continuation | Contributes label: "Settings", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | icon: "settings", | Statement / continuation | Contributes icon: "settings", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | description: "Effective configuration (read-only) and UI theme", | Call, signature or argument list | Uses configuration in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | configuration |
| 127 | component: SettingsPage, | Statement / continuation | Contributes component: SettingsPage, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 129 | ]; | Statement / continuation | Contributes ]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | /** Where the root path and unknown paths land: the first registered page. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 132 | export const HOME_PATH = PAGES[0]!.path; | Assignment / declaration | Sets or initializes state with export const HOME_PATH = PAGES[0]!.path;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | /** Product name shown in the browser tab (index.html uses the same). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 135 | export const APP_TITLE = "Humanoid Robot Control Center"; | Assignment / declaration | Sets or initializes state with export const APP_TITLE = "Humanoid Robot Control Center";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | /** The registered page for a route path, or undefined (unknown paths redirect). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 138 | export function pageForPath(pathname: string): PageDefinition \| undefined { | Type, namespace or function declaration | Introduces export function pageForPath(pathname: string): PageDefinition \| undefined {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 139 | const path = pathname.replace(/\\/+$/, "") \|\| "/"; | Assignment / declaration | Sets or initializes state with const path = pathname.replace(/\\/+$/, "") \|\| "/";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 140 | return PAGES.find((page) =&gt; page.path === path); | Control transfer | Executes return PAGES.find((page) =&gt; page.path === path); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 141 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | /** The name shown in the top-bar tab and title. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 144 | export function pageTitle(page: PageDefinition): string { | Type, namespace or function declaration | Introduces export function pageTitle(page: PageDefinition): string {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 145 | return page.title ?? page.label; | Control transfer | Executes return page.title ?? page.label; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 146 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | /** Browser tab title for a route: "Teleop · Humanoid Robot Control Center". */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 149 | export function documentTitle(pathname: string): string { | Type, namespace or function declaration | Introduces export function documentTitle(pathname: string): string {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 150 | const page = pageForPath(pathname); | Assignment / declaration | Sets or initializes state with const page = pageForPath(pathname);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 151 | return page ? `${page.label} · ${APP_TITLE}` : APP_TITLE; | Control transfer | Executes return page ? `${page.label} · ${APP_TITLE}` : APP_TITLE; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 152 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-b774a08a175a40"></a>

#### 10.448 Booster_T2/dashboard/frontend/src/architecture.test.ts

- Package and format — · typescript · browser / Node.js build. 330 lines.
- Role architecture.test — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Stage 05.07 frontend architecture guards (robot identity and isolation).
    3   * Reads source files as text; test files are excluded so they may stub.
    4   */
    5  import { readdirSync, readFileSync } from "node:fs";
    6  import { join, relative } from "node:path";
    7  import { fileURLToPath } from "node:url";
    8  import { describe, expect, it } from "vitest";
    9  
   10  const SRC = fileURLToPath(new URL(".", import.meta.url));
   11  const files = readdirSync(SRC, { recursive: true, encoding: "utf8" })
   12    .filter((f) => /\.(ts|tsx)$/.test(f) && !/\.test\.tsx?$/.test(f) && !f.startsWith("test/"))
   13    .map((f) => relative(SRC, join(SRC, f)).split("\\").join("/"));
   14  const source = Object.fromEntries(files.map((f) => [f, readFileSync(join(SRC, f), "utf8")]));
   15  const code = (f: string) => source[f]!.replace(/\/\*[\s\S]*?\*\//g, "").replace(/^\s*\/\/.*$/gm, "");
   16  const using = (pattern: RegExp) => files.filter((f) => pattern.test(code(f))).sort();
   17  
   18  describe("frontend architecture (Stage 05)", () => {
   19    it("imports no robot SDK, ROS or DDS client", () => {
   20      expect(using(/from\s+["'][^"']*(unitree|booster_robotics|rclpy|roslib|rosbridge|cyclonedds)/i)).toEqual([]);
   21    });
   22  
   23    it("has exactly one active-robot store", () => {
   24      expect(using(/\bactive\s*:\s*RobotDescriptor\b/)).toEqual(["stores/robotStore.ts"]);
   25    });
   26  
   27    it("talks to the backend only through apiClient and the telemetry socket", () => {
   28      expect(using(/\bfetch\s*\(/)).toEqual(["services/apiClient.ts"]);
   29      expect(using(/new\s+WebSocket\s*\(/)).toEqual(["services/telemetrySocket.ts"]);
   30    });
   31  
   32    it("never reloads the page and keeps no robot state in browser storage", () => {
   33      expect(using(/location\.reload/)).toEqual([]);
   34      expect(using(/localStorage/)).toEqual(["utils/theme.ts"]);
   35    });
   36  
   37    it("never sets a payload robot_id from the active robot", () => {
   38      expect(using(/robot_id\s*[:=][^,;\n]*\bactive/)).toEqual([]);
   39    });
   40  
   41    it("reads the raw snapshot only in the identity-gated places", () => {
   42      // useRobotScopedSnapshot (Stages 23–26) gates every robot-scoped REST snapshot on its robot_id.
   43      expect(using(/\(s\)\s*=>\s*\(?s\.snapshot\b/)).toEqual(["hooks/useLiveView.ts", "hooks/useRobotScopedSnapshot.ts", "layouts/DashboardLayout.tsx"]);
   44    });
   45  
   46    it("reads robot-specific config only through the identity gate", () => {
   47      // The top bar's status menu uses global config fields (version, mode). Stage 31: Settings reads the robot-neutral schema instead.
   48      expect(using(/\(s\)\s*=>\s*s\.config\b/)).toEqual(["hooks/useRobotIdentity.ts", "layouts/TopStatusBar.tsx"]);
   49    });
   50  
   51    it("sends teleop commands only through the robot-scoped client (Stage 14)", () => {
   52      // The deprecated /api/teleop/* aliases are for external callers only.
   53      expect(using(/\/api\/teleop\b/)).toEqual([]);
   54      expect(using(/\/teleop\/(cmd-vel|deadman|execute-request|stop)\b/)).toEqual([]);
   55      // Every teleop client is built for the active robot of the one robot store.
   56      // Stage 26: Navigation no longer sends the teleop STOP (G14); only the keyboard teleop does.
   57      const callers = using(/\bapi\.teleop\b/);
   58      expect(callers).toEqual(["hooks/useKeyboardTeleop.ts"]);
   59      for (const f of callers) {
   60        expect(code(f), f).toMatch(/useRobotStore\(\(s\) => s\.active\?\.id/);
   61        expect(code(f), f).toMatch(/\bapi\.teleop\(robotId\)/);
   62        expect(code(f), f).not.toMatch(/api\.teleop\(\s*["'`]/); // never a literal robot id
   63      }
   64    });
   65  
   66    it("reads and requests motions only through the robot-scoped client (Stage 15)", () => {
   67      // The deprecated /api/motions/* aliases are for external callers only.
   68      expect(using(/\/api\/motions\b/)).toEqual([]);
   69      expect(using(/["'`/]motions\/(catalog|log)\b|\/request["'`]/).filter((f) => f !== "services/apiClient.ts")).toEqual([]);
   70      // One caller, bound to the active robot of the one robot store.
   71      expect(using(/\bapi\.motions\b/)).toEqual(["hooks/useMotions.ts"]);
   72      expect(code("hooks/useMotions.ts")).toMatch(/useActiveRobotId\(\)/);
   73      expect(code("hooks/useMotions.ts")).toMatch(/\bapi\.motions\(id\)/);
   74      expect(code("hooks/useMotions.ts")).not.toMatch(/api\.motions\(\s*["'`]/); // never a literal robot id
   75    });
   76  
   77    it("needs no robot-specific motion field; only the motion service may request physical execution (Stages 16-18; 2026-10-07)", () => {
   78      // Booster facts (t2_support, sdk_call, section) are optional extensions, never read by name.
   79      expect(using(/\b(sdk_call|t2_support|T2Support|DRY_RUN_OK|execution_path)\b/)).toEqual([]);
   80      // One place sends motion requests (and one manipulation requests, Stage 27), with software modes only.
   81      expect(using(/\.request\(\s*actionId/)).toEqual(["services/robotManipulation.ts", "services/robotMotions.ts"]);
   82      expect(code("services/robotManipulation.ts")).toMatch(/type ManipulationMode = "dry_run" \| "simulate";/);
   83      expect(code("services/robotMotions.ts")).toMatch(/client\.request\(actionId, mode, closure, requestId\)/);
   84      // Execute (Motions page) is a physical request the backend's physical execution policy decides.
   85      expect(code("services/robotMotions.ts")).toMatch(/type PageMotionMode = "dry_run" \| "simulate" \| "physical";/);
   86      expect(using(/["']physical["']/)).toEqual(["services/robotMotions.ts", "types/motions.ts"]);
   87      expect(using(/["']execute["']/)).toEqual([]);
   88    });
   89  
   90    it("validates identity wherever robot-specific REST data is fetched", () => {
   91      // Stage 28: AI reads use the shared robot-scoped hook (identity-gated); AI commands check isCurrent + robot_id.
   92      for (const f of using(/api\.(motions|ai|status)\b/)) {
   93        expect(code(f), f).toMatch(/robotIdentity|useRobotIdentity|useRobotScopedSnapshot|isCurrent/);
   94      }
   95    });
   96  });
   97  
   98  describe("Sensors page (Stage 23, robot-neutral)", () => {
   99    const sensorFiles = files.filter((f) => f.startsWith("components/sensors/") || f === "pages/SensorsPage.tsx");
  100  
  101    it("reads only the common sensor model, never the Booster-shaped telemetry snapshot", () => {
  102      expect(sensorFiles.length).toBeGreaterThan(5);
  103      for (const f of sensorFiles) {
  104        expect(code(f), f).not.toMatch(/useSensorView|useLiveView|DashboardSnapshot|RobotLiveState|robot_state\b|JointState\b/);
  105      }
  106    });
  107  
  108    it("knows no robot: no robot names, topics, layouts or joint counts", () => {
  109      for (const f of sensorFiles) {
  110        expect(code(f), f).not.toMatch(/booster|unitree|\bT2\b|\bR1\b|low_state|lowstate|JointIndexWith7DofArm|stereo|\b(29|26)\b/i);
  111      }
  112    });
  113  
  114    it("sensor data reaches the page only through the robot-scoped sensor route", () => {
  115      expect(using(/\bapi\.sensors\b/)).toEqual(["hooks/useRobotSensors.ts"]);
  116      // The microphone (status, level, live sound) only through its robot-scoped hook.
  117      expect(using(/\bapi\.audio\b/)).toEqual(["hooks/useRobotAudio.ts"]);
  118      expect(using(/\buseSensorStore\b/)).toEqual(["hooks/useRobotSensors.ts", "stores/sensorStore.ts"]);
  119    });
  120  });
  121  
  122  describe("Safety page (Stage 24, observation only)", () => {
  123    const safetyFiles = files.filter((f) => f.startsWith("components/safety/") || f === "pages/SafetyPage.tsx" || f === "utils/safetyView.ts");
  124  
  125    it("has no control and no handler: nothing can enable, accept, arm or bypass", () => {
  126      expect(safetyFiles.length).toBeGreaterThanOrEqual(3);
  127      for (const f of safetyFiles) {
  128        expect(code(f), f).not.toMatch(/<button|<input|<select|onClick|onChange|role="switch"|\bpost\b|\bfetch\b/);
  129      }
  130    });
  131  
  132    it("reads the safety status only through the robot-scoped GET client", () => {
  133      expect(using(/\bapi\.safety\b/)).toEqual(["hooks/useRobotSafety.ts"]);
  134      expect(code("services/apiClient.ts")).toMatch(/safety: \(robotId: RobotId\) => forRobot\(robotId, \(\) => request<SafetySnapshot>\(safetyUrl\(robotId\)\)\)/);
  135      expect(using(/post<[^>]*>\(safetyUrl/)).toEqual([]);
  136    });
  137  
  138    it("never shows unknown in a healthy tone and never labels STOP an emergency stop", () => {
  139      expect(code("utils/safetyView.ts")).toMatch(/UNKNOWN: "neutral"/);
  140      for (const f of safetyFiles) expect(code(f), f).not.toMatch(/e-?stop/i);
  141    });
  142  });
  143  
  144  describe("Perception page (2026-10-07: the dashboard's own perception functions)", () => {
  145    const perceptionFiles = files.filter(
  146      (f) => f.startsWith("components/perception/") || f === "pages/PerceptionPage.tsx" || f === "types/perceptionRuntime.ts",
  147    );
  148  
  149    it("knows no robot: no robot names, vendors or SDK clients", () => {
  150      expect(perceptionFiles.length).toBeGreaterThanOrEqual(3);
  151      for (const f of perceptionFiles) {
  152        expect(code(f), f).not.toMatch(/booster|unitree|\bT2\b|\bR1\b|VisionClient/i);
  153      }
  154    });
  155  
  156    it("shows only the frames the backend processed: no socket, object URL or raw camera decode", () => {
  157      for (const f of perceptionFiles) expect(code(f), f).not.toMatch(/new WebSocket|createObjectURL|telemetrySocket|fetchCameraFrame|rawImage/);
  158    });
  159  
  160    it("reads and switches perception functions only through the robot-scoped client", () => {
  161      expect(using(/\bapi\.perceptionRuntime\b/)).toEqual(["hooks/usePerceptionRuntime.ts"]);
  162      expect(code("hooks/usePerceptionRuntime.ts")).toMatch(/useRobotScopedSnapshot/);
  163      expect(code("hooks/usePerceptionRuntime.ts")).toMatch(/current\.current === id && status\.robot_id === id/);
  164    });
  165  
  166    it("offers no command: perception switches only run or stop analysis", () => {
  167      for (const f of perceptionFiles) expect(code(f), f).not.toMatch(/api\.(teleop|motions|manipulation|navigation|ai)\b|useKeyboardTeleop|useMotions/);
  168    });
  169  });
  170  
  171  describe("Navigation page (RTAB-Map mapping)", () => {
  172    const navFiles = files.filter(
  173      (f) =>
  174        f.startsWith("components/navigation/") ||
  175        ["pages/NavigationPage.tsx", "hooks/useRobotMapping.ts", "hooks/useOccupancyGrid.ts", "stores/mappingStore.ts", "utils/occupancyGrid.ts"].includes(f),
  176    );
  177  
  178    it("never reaches a command path: mapping reads the robot's sensors only", () => {
  179      expect(navFiles.length).toBeGreaterThanOrEqual(7);
  180      for (const f of navFiles) {
  181        expect(code(f), f).not.toMatch(/api\.(teleop|motions|manipulation|ai)\b|teleopCommandUrl|\/teleop\/|useKeyboardTeleop|cmdVel|navigation\/goal|navigation\/cancel/);
  182      }
  183    });
  184  
  185    it("reads and runs mapping only through the robot-scoped client", () => {
  186      expect(using(/\bapi\.mapping\b/)).toEqual(["hooks/useRobotMapping.ts"]);
  187      expect(code("hooks/useRobotMapping.ts")).toMatch(/useRobotScopedSnapshot/);
  188      expect(code("hooks/useRobotMapping.ts")).toMatch(/current\.current === id && status\.robot_id === id/);
  189      expect(using(/\bfetchMapGrid\b/)).toEqual(["hooks/useOccupancyGrid.ts", "services/apiClient.ts"]);
  190      expect(code("hooks/useOccupancyGrid.ts")).toMatch(/headers\.get\("X-Robot-Id"\) !== activeId/);
  191      // The page sends no navigation goal and no navigation stop (no robot offers them).
  192      expect(using(/navigation\/goal|navigation\/cancel|\bapi\.navigation\b/)).toEqual([]);
  193    });
  194  
  195    it("knows no robot, topic or frame names: the backend's status says them", () => {
  196      for (const f of navFiles) expect(code(f), f).not.toMatch(/booster|unitree|\bT2\b|low_state|imu\/data|\/camera\/|\bnav2\b|move_base/i);
  197    });
  198  });
  199  
  200  describe("Manipulation page (Stage 27)", () => {
  201    const manipFiles = files.filter(
  202      (f) => f.startsWith("components/manipulation/") || ["pages/ManipulationPage.tsx", "services/robotManipulation.ts", "hooks/useRobotManipulation.ts", "stores/manipulationStore.ts"].includes(f),
  203    );
  204  
  205    it("reads only the common manipulation model and knows no robot, layout or SDK call", () => {
  206      expect(manipFiles.length).toBeGreaterThanOrEqual(5);
  207      for (const f of manipFiles) {
  208        expect(code(f), f).not.toMatch(/useSensorView|useLiveView|DashboardSnapshot|robot_state|low_state|useMotions|api\.motions|motionUrls/);
  209        expect(code(f), f).not.toMatch(/booster|unitree|\bT2\b|\bR1\b|JointIndexWith7DofArm|ControlDexterousHand|ControlGripper|sdk_call|t2_support|GetActionList|\.png/i);
  210      }
  211    });
  212  
  213    it("has no low-level arm control: no joint, motor, Cartesian or trajectory command", () => {
  214      for (const f of manipFiles) expect(code(f), f).not.toMatch(/lowcmd|joint_command|setJoint|motor_cmd|cartesian\s*\(|trajectory|inverseKinematics|\bik\(/i);
  215      expect(using(/manipulation\/request/)).toEqual(["services/apiClient.ts"]);
  216    });
  217  
  218    it("sends manipulation requests only for an explicit robot through the robot-scoped client", () => {
  219      expect(using(/\bapi\.manipulation\(/).sort()).toEqual(["components/manipulation/ManipPanels.tsx", "hooks/useRobotManipulation.ts"]);
  220      expect(code("components/manipulation/ManipPanels.tsx")).toMatch(/api\.manipulation\(commandRobot\)/);
  221      expect(code("components/manipulation/ManipPanels.tsx")).not.toMatch(/api\.manipulation\(\s*["'`]/);
  222    });
  223  
  224    it("offers a request control only for an action the robot offers in the selected mode", () => {
  225      expect(code("components/manipulation/ManipPanels.tsx")).toMatch(/snapshot\.commands\.supported && mode !== null && a\.modes\.includes\(mode\)/);
  226    });
  227  });
  228  
  229  describe("AI page (Stage 28)", () => {
  230    const aiFiles = files.filter(
  231      (f) => f.startsWith("components/ai/") || ["pages/AiPage.tsx", "services/robotTasks.ts", "hooks/useRobotAi.ts", "stores/aiStore.ts"].includes(f),
  232    );
  233  
  234    it("reads only common AI context, tasks and conversation; knows no robot, SDK or provider", () => {
  235      expect(aiFiles.length).toBeGreaterThanOrEqual(5);
  236      for (const f of aiFiles) {
  237        expect(code(f), f).not.toMatch(/useSensorView|useLiveView|DashboardSnapshot|robot_state|useMotions|api\.motions|api\.teleop|api\.manipulation|api\.navigation/);
  238        expect(code(f), f).not.toMatch(/booster|unitree|\bT2\b|\bR1\b|sdk_call|ChangeMode|LowCmd|openai|anthropic|ollama|gpt-|apiKey|api_key/i);
  239      }
  240    });
  241  
  242    it("can never request physical execution or change the physical policy", () => {
  243      for (const f of aiFiles) expect(code(f), f).not.toMatch(/["']physical["']|policy_enabled|hardware_accept|physical_enabled/);
  244      expect(code("services/robotTasks.ts")).toMatch(/type TaskMode = "dry_run" \| "simulate";/);
  245    });
  246  
  247    it("sends AI task commands only for an explicit robot through the robot-scoped client", () => {
  248      expect(using(/\bapi\.ai\(/).sort()).toEqual(["components/ai/AiPanels.tsx", "hooks/useRobotAi.ts"]);
  249      expect(code("components/ai/AiPanels.tsx")).not.toMatch(/api\.ai\(\s*["'`]/);
  250      expect(using(/ai\/tasks|ai\/context|ai\/conversation/)).toEqual(["services/apiClient.ts"]);
  251      expect(using(/\/api\/ai\/state/)).toEqual([]);
  252    });
  253  });
  254  
  255  
  256  describe("Replay page (Stage 29)", () => {
  257    const replayFiles = files.filter(
  258      (f) => f.startsWith("components/replay/") || ["pages/ReplayPage.tsx", "services/replayPlayer.ts", "hooks/useReplay.ts", "stores/replayStore.ts", "utils/replayTimeline.ts"].includes(f),
  259    );
  260  
  261    it("has no command path: no teleop, motion, manipulation, navigation or AI client", () => {
  262      expect(replayFiles.length).toBeGreaterThanOrEqual(6);
  263      for (const f of replayFiles) {
  264        expect(code(f), f).not.toMatch(/api\.(teleop|motions|manipulation|navigation|ai)\b|useKeyboardTeleop|sendGoal|sendManipulation|runTask|proposeTask|requestMotion/);
  265      }
  266    });
  267  
  268    it("never writes or reads live state: no live, health, runtime or robot-scoped store, no telemetry socket", () => {
  269      for (const f of replayFiles) {
  270        expect(code(f), f).not.toMatch(/useTelemetryStore|useHealthStore|useSensorStore|useNavigationStore|useManipulationStore|useAi\w*Store|createRobotScopedStore|telemetrySocket|useLiveView|useSensorView/);
  271        // A session belongs to the robot that recorded it: the active selection is never read.
  272        expect(code(f), f).not.toMatch(/useActiveRobotId|useRobotIdentity|s\.active\b/);
  273      }
  274    });
  275  
  276    it("reads replay data only through the replay client", () => {
  277      expect(using(/\bapi\.replay\./).sort()).toEqual(["components/replay/ReplayPanels.tsx", "services/replayPlayer.ts"]);
  278      expect(using(/\/api\/replay\//)).toEqual(["services/apiClient.ts"]);
  279      expect(code("services/replayPlayer.ts")).not.toMatch(/\bpost\b|method:/);
  280    });
  281  });
  282  
  283  describe("Logs page (Stage 30)", () => {
  284    const logFiles = files.filter(
  285      (f) => f.startsWith("components/logs/") || ["pages/LogsPage.tsx", "services/logsQuery.ts", "hooks/useLogs.ts", "stores/logsStore.ts"].includes(f),
  286    );
  287  
  288    it("never renders log text as markup", () => {
  289      expect(logFiles.length).toBeGreaterThanOrEqual(5);
  290      expect(using(/dangerouslySetInnerHTML|innerHTML\s*=/)).toEqual([]);
  291    });
  292  
  293    it("never infers ownership from the active robot and sends no command", () => {
  294      for (const f of logFiles) {
  295        expect(code(f), f).not.toMatch(/useActiveRobotId|s\.active\b|robot_id\s*[:=][^,;\n]*active/);
  296        expect(code(f), f).not.toMatch(/api\.(teleop|motions|manipulation|navigation|ai)\b|\bpost</);
  297      }
  298    });
  299  });
  300  
  301  describe("Settings page (Stage 31)", () => {
  302    const settingsFiles = files.filter(
  303      (f) => f.startsWith("components/settings/") || ["pages/SettingsPage.tsx", "services/configActions.ts", "hooks/useConfigSchema.ts", "stores/configStore.ts"].includes(f),
  304    );
  305  
  306    it("is schema-driven: no robot identity, topic or limit written into the page", () => {
  307      expect(settingsFiles.length).toBeGreaterThanOrEqual(5);
  308      for (const f of settingsFiles) {
  309        expect(code(f), f).not.toMatch(/T2 · 31 DoF|booster|unitree|\/low_state|vx_max|robot_variant|useRobotConfig|s\.config\b/i);
  310      }
  311    });
  312  
  313    it("offers no physical-enable, acceptance, arming or safety-bypass control", () => {
  314      for (const f of settingsFiles) expect(code(f), f).not.toMatch(/enable physical|physical_enable|hardware accepted|arm robot|initiali[sz]e robot|bypass/i);
  315    });
  316  
  317    it("changes configuration only through the configuration client", () => {
  318      expect(using(/\bapi\.configChange\(/)).toEqual(["services/configActions.ts"]);
  319      expect(using(/\/api\/config\/values/)).toEqual(["services/apiClient.ts"]);
  320    });
  321  });
  322  
  323  
  324  describe("Configuration persistence UI (Stage 32)", () => {
  325    it("applies an import only through an explicit action, never from the preview", () => {
  326      expect(using(/\bapi\.configImportApply\(/)).toEqual(["services/configActions.ts"]);
  327      const preview = code("services/configActions.ts").split("export async function previewImport")[1]!.split("export function")[0]!;
  328      expect(preview).not.toMatch(/configImportApply|configChange|configRollback/);
  329    });
  330  });
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Stage 05.07 frontend architecture guards (robot identity and isolation). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * Reads source files as text; test files are excluded so they may stub. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | import { readdirSync, readFileSync } from "node:fs"; | Statement / continuation | Contributes import { readdirSync, readFileSync } from "node:fs"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | import { join, relative } from "node:path"; | Statement / continuation | Contributes import { join, relative } from "node:path"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | import { fileURLToPath } from "node:url"; | Statement / continuation | Contributes import { fileURLToPath } from "node:url"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | import { describe, expect, it } from "vitest"; | Statement / continuation | Contributes import { describe, expect, it } from "vitest"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | const SRC = fileURLToPath(new URL(".", import.meta.url)); | Assignment / declaration | Sets or initializes state with const SRC = fileURLToPath(new URL(".", import.meta.url));. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | const files = readdirSync(SRC, { recursive: true, encoding: "utf8" }) | Assignment / declaration | Sets or initializes state with const files = readdirSync(SRC, { recursive: true, encoding: "utf8" }). | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 | .filter((f) =&gt; /\\.(ts\|tsx)$/.test(f) && !/\\.test\\.tsx?$/.test(f) && !f.startsWith("test/")) | Call, signature or argument list | Uses .filter in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .filter |
| 13 | .map((f) =&gt; relative(SRC, join(SRC, f)).split("\\\\").join("/")); | Call, signature or argument list | Uses .map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .map |
| 14 | const source = Object.fromEntries(files.map((f) =&gt; [f, readFileSync(join(SRC, f), "utf8")])); | Assignment / declaration | Sets or initializes state with const source = Object.fromEntries(files.map((f) =&gt; [f, readFileSync(join(SRC, f), "utf8")]));. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | const code = (f: string) =&gt; source[f]!.replace(/\\/\\*[\\s\\S]*?\\*\\//g, "").replace(/^\\s*\\/\\/.*$/gm, ""); | Assignment / declaration | Sets or initializes state with const code = (f: string) =&gt; source[f]!.replace(/\\/\\*[\\s\\S]*?\\*\\//g, "").replace(/^\\s*\\/\\/.*$/gm, "");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | const using = (pattern: RegExp) =&gt; files.filter((f) =&gt; pattern.test(code(f))).sort(); | Assignment / declaration | Sets or initializes state with const using = (pattern: RegExp) =&gt; files.filter((f) =&gt; pattern.test(code(f))).sort();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | describe("frontend architecture (Stage 05)", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 19 | it("imports no robot SDK, ROS or DDS client", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 20 | expect(using(/from\\s+["'][^"']*(unitree\|booster_robotics\|rclpy\|roslib\|rosbridge\|cyclonedds)/i)).toEqual([]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 21 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | it("has exactly one active-robot store", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 24 | expect(using(/\\bactive\\s*:\\s*RobotDescriptor\\b/)).toEqual(["stores/robotStore.ts"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 25 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | it("talks to the backend only through apiClient and the telemetry socket", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 28 | expect(using(/\\bfetch\\s*\\(/)).toEqual(["services/apiClient.ts"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 29 | expect(using(/new\\s+WebSocket\\s*\\(/)).toEqual(["services/telemetrySocket.ts"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 30 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | it("never reloads the page and keeps no robot state in browser storage", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 33 | expect(using(/location\\.reload/)).toEqual([]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 34 | expect(using(/localStorage/)).toEqual(["utils/theme.ts"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 35 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | it("never sets a payload robot_id from the active robot", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 38 | expect(using(/robot_id\\s*[:=][^,;\\n]*\\bactive/)).toEqual([]); | Assignment / declaration | Sets or initializes state with expect(using(/robot_id\\s*[:=][^,;\\n]*\\bactive/)).toEqual([]);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | it("reads the raw snapshot only in the identity-gated places", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 42 | // useRobotScopedSnapshot (Stages 23–26) gates every robot-scoped REST snapshot on its robot_id. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 43 | expect(using(/\\(s\\)\\s*=&gt;\\s*\\(?s\\.snapshot\\b/)).toEqual(["hooks/useLiveView.ts", "hooks/useRobotScopedSnapshot.ts", "layouts/DashboardLayout.tsx"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 44 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | it("reads robot-specific config only through the identity gate", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 47 | // The top bar's status menu uses global config fields (version, mode). Stage 31: Settings reads the robot-neutral schema instead. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | expect(using(/\\(s\\)\\s*=&gt;\\s*s\\.config\\b/)).toEqual(["hooks/useRobotIdentity.ts", "layouts/TopStatusBar.tsx"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 49 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | it("sends teleop commands only through the robot-scoped client (Stage 14)", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 52 | // The deprecated /api/teleop/* aliases are for external callers only. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 53 | expect(using(/\\/api\\/teleop\\b/)).toEqual([]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 54 | expect(using(/\\/teleop\\/(cmd-vel\|deadman\|execute-request\|stop)\\b/)).toEqual([]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 55 | // Every teleop client is built for the active robot of the one robot store. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 56 | // Stage 26: Navigation no longer sends the teleop STOP (G14); only the keyboard teleop does. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 57 | const callers = using(/\\bapi\\.teleop\\b/); | Assignment / declaration | Sets or initializes state with const callers = using(/\\bapi\\.teleop\\b/);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 | expect(callers).toEqual(["hooks/useKeyboardTeleop.ts"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 59 | for (const f of callers) { | Branch, loop or handler | Controls the following block with for (const f of callers) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 60 | expect(code(f), f).toMatch(/useRobotStore\\(\\(s\\) =&gt; s\\.active\\?\\.id/); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 61 | expect(code(f), f).toMatch(/\\bapi\\.teleop\\(robotId\\)/); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 62 | expect(code(f), f).not.toMatch(/api\\.teleop\\(\\s*["'`]/); // never a literal robot id | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 63 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | it("reads and requests motions only through the robot-scoped client (Stage 15)", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 67 | // The deprecated /api/motions/* aliases are for external callers only. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 68 | expect(using(/\\/api\\/motions\\b/)).toEqual([]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 69 | expect(using(/["'`/]motions\\/(catalog\|log)\\b\|\\/request["'`]/).filter((f) =&gt; f !== "services/apiClient.ts")).toEqual([]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 70 | // One caller, bound to the active robot of the one robot store. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 71 | expect(using(/\\bapi\\.motions\\b/)).toEqual(["hooks/useMotions.ts"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 72 | expect(code("hooks/useMotions.ts")).toMatch(/useActiveRobotId\\(\\)/); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 73 | expect(code("hooks/useMotions.ts")).toMatch(/\\bapi\\.motions\\(id\\)/); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 74 | expect(code("hooks/useMotions.ts")).not.toMatch(/api\\.motions\\(\\s*["'`]/); // never a literal robot id | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 75 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | it("needs no robot-specific motion field; only the motion service may request physical execution (Stages 16-18; 2026-10-07)", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 78 | // Booster facts (t2_support, sdk_call, section) are optional extensions, never read by name. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 79 | expect(using(/\\b(sdk_call\|t2_support\|T2Support\|DRY_RUN_OK\|execution_path)\\b/)).toEqual([]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 80 | // One place sends motion requests (and one manipulation requests, Stage 27), with software modes only. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 81 | expect(using(/\\.request\\(\\s*actionId/)).toEqual(["services/robotManipulation.ts", "services/robotMotions.ts"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 82 | expect(code("services/robotManipulation.ts")).toMatch(/type ManipulationMode = "dry_run" \\\| "simulate";/); | Assignment / declaration | Sets or initializes state with expect(code("services/robotManipulation.ts")).toMatch(/type ManipulationMode = "dry_run" \\\| "simulate";/);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 83 | expect(code("services/robotMotions.ts")).toMatch(/client\\.request\\(actionId, mode, closure, requestId\\)/); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 84 | // Execute (Motions page) is a physical request the backend's physical execution policy decides. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 85 | expect(code("services/robotMotions.ts")).toMatch(/type PageMotionMode = "dry_run" \\\| "simulate" \\\| "physical";/); | Assignment / declaration | Sets or initializes state with expect(code("services/robotMotions.ts")).toMatch(/type PageMotionMode = "dry_run" \\\| "simulate" \\\| "physical";/);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 86 | expect(using(/["']physical["']/)).toEqual(["services/robotMotions.ts", "types/motions.ts"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 87 | expect(using(/["']execute["']/)).toEqual([]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 88 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | it("validates identity wherever robot-specific REST data is fetched", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 91 | // Stage 28: AI reads use the shared robot-scoped hook (identity-gated); AI commands check isCurrent + robot_id. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 92 | for (const f of using(/api\\.(motions\|ai\|status)\\b/)) { | Branch, loop or handler | Controls the following block with for (const f of using(/api\\.(motions\|ai\|status)\\b/)) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 93 | expect(code(f), f).toMatch(/robotIdentity\|useRobotIdentity\|useRobotScopedSnapshot\|isCurrent/); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 94 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | describe("Sensors page (Stage 23, robot-neutral)", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 99 | const sensorFiles = files.filter((f) =&gt; f.startsWith("components/sensors/") \|\| f === "pages/SensorsPage.tsx"); | Assignment / declaration | Sets or initializes state with const sensorFiles = files.filter((f) =&gt; f.startsWith("components/sensors/") \|\| f === "pages/SensorsPage.tsx");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | it("reads only the common sensor model, never the Booster-shaped telemetry snapshot", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 102 | expect(sensorFiles.length).toBeGreaterThan(5); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 103 | for (const f of sensorFiles) { | Branch, loop or handler | Controls the following block with for (const f of sensorFiles) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 104 | expect(code(f), f).not.toMatch(/useSensorView\|useLiveView\|DashboardSnapshot\|RobotLiveState\|robot_state\\b\|JointState\\b/); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 105 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | it("knows no robot: no robot names, topics, layouts or joint counts", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 109 | for (const f of sensorFiles) { | Branch, loop or handler | Controls the following block with for (const f of sensorFiles) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 110 | expect(code(f), f).not.toMatch(/booster\|unitree\|\\bT2\\b\|\\bR1\\b\|low_state\|lowstate\|JointIndexWith7DofArm\|stereo\|\\b(29\|26)\\b/i); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 111 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 112 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | it("sensor data reaches the page only through the robot-scoped sensor route", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 115 | expect(using(/\\bapi\\.sensors\\b/)).toEqual(["hooks/useRobotSensors.ts"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 116 | // The microphone (status, level, live sound) only through its robot-scoped hook. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 117 | expect(using(/\\bapi\\.audio\\b/)).toEqual(["hooks/useRobotAudio.ts"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 118 | expect(using(/\\buseSensorStore\\b/)).toEqual(["hooks/useRobotSensors.ts", "stores/sensorStore.ts"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 119 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | describe("Safety page (Stage 24, observation only)", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 123 | const safetyFiles = files.filter((f) =&gt; f.startsWith("components/safety/") \|\| f === "pages/SafetyPage.tsx" \|\| f === "utils/safetyView.ts"); | Assignment / declaration | Sets or initializes state with const safetyFiles = files.filter((f) =&gt; f.startsWith("components/safety/") \|\| f === "pages/SafetyPage.tsx" \|\| f === "utils/safetyView.ts");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | it("has no control and no handler: nothing can enable, accept, arm or bypass", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 126 | expect(safetyFiles.length).toBeGreaterThanOrEqual(3); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 127 | for (const f of safetyFiles) { | Branch, loop or handler | Controls the following block with for (const f of safetyFiles) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 128 | expect(code(f), f).not.toMatch(/&lt;button\|&lt;input\|&lt;select\|onClick\|onChange\|role="switch"\|\\bpost\\b\|\\bfetch\\b/); | Assignment / declaration | Sets or initializes state with expect(code(f), f).not.toMatch(/&lt;button\|&lt;input\|&lt;select\|onClick\|onChange\|role="switch"\|\\bpost\\b\|\\bfetch\\b/);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 129 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 130 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | it("reads the safety status only through the robot-scoped GET client", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 133 | expect(using(/\\bapi\\.safety\\b/)).toEqual(["hooks/useRobotSafety.ts"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 134 | expect(code("services/apiClient.ts")).toMatch(/safety: \\(robotId: RobotId\\) =&gt; forRobot\\(robotId, \\(\\) =&gt; request&lt;SafetySnapshot&gt;\\(safetyUrl\\(robotId\\)\\)\\)/); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 135 | expect(using(/post&lt;[^&gt;]*&gt;\\(safetyUrl/)).toEqual([]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 136 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | it("never shows unknown in a healthy tone and never labels STOP an emergency stop", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 139 | expect(code("utils/safetyView.ts")).toMatch(/UNKNOWN: "neutral"/); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 140 | for (const f of safetyFiles) expect(code(f), f).not.toMatch(/e-?stop/i); | Branch, loop or handler | Controls the following block with for (const f of safetyFiles) expect(code(f), f).not.toMatch(/e-?stop/i);. | Can change which calls and state updates execute. | Enclosing implementation |
| 141 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | describe("Perception page (2026-10-07: the dashboard's own perception functions)", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 145 | const perceptionFiles = files.filter( | Assignment / declaration | Sets or initializes state with const perceptionFiles = files.filter(. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 146 | (f) =&gt; f.startsWith("components/perception/") \|\| f === "pages/PerceptionPage.tsx" \|\| f === "types/perceptionRuntime.ts", | Call, signature or argument list | Uses f.startsWith in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | f.startsWith |
| 147 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | it("knows no robot: no robot names, vendors or SDK clients", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 150 | expect(perceptionFiles.length).toBeGreaterThanOrEqual(3); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 151 | for (const f of perceptionFiles) { | Branch, loop or handler | Controls the following block with for (const f of perceptionFiles) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 152 | expect(code(f), f).not.toMatch(/booster\|unitree\|\\bT2\\b\|\\bR1\\b\|VisionClient/i); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 153 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 154 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | it("shows only the frames the backend processed: no socket, object URL or raw camera decode", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 157 | for (const f of perceptionFiles) expect(code(f), f).not.toMatch(/new WebSocket\|createObjectURL\|telemetrySocket\|fetchCameraFrame\|rawImage/); | Branch, loop or handler | Controls the following block with for (const f of perceptionFiles) expect(code(f), f).not.toMatch(/new WebSocket\|createObjectURL\|telemetrySocket\|fetchCameraFrame\|rawImage/);. | Can change which calls and state updates execute. | Enclosing implementation |
| 158 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | it("reads and switches perception functions only through the robot-scoped client", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 161 | expect(using(/\\bapi\\.perceptionRuntime\\b/)).toEqual(["hooks/usePerceptionRuntime.ts"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 162 | expect(code("hooks/usePerceptionRuntime.ts")).toMatch(/useRobotScopedSnapshot/); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 163 | expect(code("hooks/usePerceptionRuntime.ts")).toMatch(/current\\.current === id && status\\.robot_id === id/); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 164 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 | it("offers no command: perception switches only run or stop analysis", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 167 | for (const f of perceptionFiles) expect(code(f), f).not.toMatch(/api\\.(teleop\|motions\|manipulation\|navigation\|ai)\\b\|useKeyboardTeleop\|useMotions/); | Branch, loop or handler | Controls the following block with for (const f of perceptionFiles) expect(code(f), f).not.toMatch(/api\\.(teleop\|motions\|manipulation\|navigation\|ai)\\b\|useKeyboardTeleop\|useMo…. | Can change which calls and state updates execute. | Enclosing implementation |
| 168 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | describe("Navigation page (RTAB-Map mapping)", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 172 | const navFiles = files.filter( | Assignment / declaration | Sets or initializes state with const navFiles = files.filter(. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 173 | (f) =&gt; | Statement / continuation | Contributes (f) =&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 174 | f.startsWith("components/navigation/") \|\| | Call, signature or argument list | Uses f.startsWith in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | f.startsWith |
| 175 | ["pages/NavigationPage.tsx", "hooks/useRobotMapping.ts", "hooks/useOccupancyGrid.ts", "stores/mappingStore.ts", "utils/occupancyGrid.ts"].includes(f), | Call, signature or argument list | Uses .includes in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | .includes |
| 176 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | it("never reaches a command path: mapping reads the robot's sensors only", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 179 | expect(navFiles.length).toBeGreaterThanOrEqual(7); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 180 | for (const f of navFiles) { | Branch, loop or handler | Controls the following block with for (const f of navFiles) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 181 | expect(code(f), f).not.toMatch(/api\\.(teleop\|motions\|manipulation\|ai)\\b\|teleopCommandUrl\|\\/teleop\\/\|useKeyboardTeleop\|cmdVel\|navigation\\/goal\|navigation\\/cancel/); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 182 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 183 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | it("reads and runs mapping only through the robot-scoped client", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 186 | expect(using(/\\bapi\\.mapping\\b/)).toEqual(["hooks/useRobotMapping.ts"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 187 | expect(code("hooks/useRobotMapping.ts")).toMatch(/useRobotScopedSnapshot/); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 188 | expect(code("hooks/useRobotMapping.ts")).toMatch(/current\\.current === id && status\\.robot_id === id/); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 189 | expect(using(/\\bfetchMapGrid\\b/)).toEqual(["hooks/useOccupancyGrid.ts", "services/apiClient.ts"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 190 | expect(code("hooks/useOccupancyGrid.ts")).toMatch(/headers\\.get\\("X-Robot-Id"\\) !== activeId/); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 191 | // The page sends no navigation goal and no navigation stop (no robot offers them). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 192 | expect(using(/navigation\\/goal\|navigation\\/cancel\|\\bapi\\.navigation\\b/)).toEqual([]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 193 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 | it("knows no robot, topic or frame names: the backend's status says them", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 196 | for (const f of navFiles) expect(code(f), f).not.toMatch(/booster\|unitree\|\\bT2\\b\|low_state\|imu\\/data\|\\/camera\\/\|\\bnav2\\b\|move_base/i); | Branch, loop or handler | Controls the following block with for (const f of navFiles) expect(code(f), f).not.toMatch(/booster\|unitree\|\\bT2\\b\|low_state\|imu\\/data\|\\/camera\\/\|\\bnav2\\b\|move_base/i);. | Can change which calls and state updates execute. | Enclosing implementation |
| 197 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 200 | describe("Manipulation page (Stage 27)", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 201 | const manipFiles = files.filter( | Assignment / declaration | Sets or initializes state with const manipFiles = files.filter(. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 202 | (f) =&gt; f.startsWith("components/manipulation/") \|\| ["pages/ManipulationPage.tsx", "services/robotManipulation.ts", "hooks/useRobotManipulation.ts", "stores/manipulationStore.ts"].includes(f), | Call, signature or argument list | Uses f.startsWith in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | f.startsWith |
| 203 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 | it("reads only the common manipulation model and knows no robot, layout or SDK call", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 206 | expect(manipFiles.length).toBeGreaterThanOrEqual(5); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 207 | for (const f of manipFiles) { | Branch, loop or handler | Controls the following block with for (const f of manipFiles) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 208 | expect(code(f), f).not.toMatch(/useSensorView\|useLiveView\|DashboardSnapshot\|robot_state\|low_state\|useMotions\|api\\.motions\|motionUrls/); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 209 | expect(code(f), f).not.toMatch(/booster\|unitree\|\\bT2\\b\|\\bR1\\b\|JointIndexWith7DofArm\|ControlDexterousHand\|ControlGripper\|sdk_call\|t2_support\|GetActionList\|\\.png/i); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 210 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 211 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 213 | it("has no low-level arm control: no joint, motor, Cartesian or trajectory command", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 214 | for (const f of manipFiles) expect(code(f), f).not.toMatch(/lowcmd\|joint_command\|setJoint\|motor_cmd\|cartesian\\s*\\(\|trajectory\|inverseKinematics\|\\bik\\(/i); | Branch, loop or handler | Controls the following block with for (const f of manipFiles) expect(code(f), f).not.toMatch(/lowcmd\|joint_command\|setJoint\|motor_cmd\|cartesian\\s*\\(\|trajectory\|inverseKinema…. | Can change which calls and state updates execute. | Enclosing implementation |
| 215 | expect(using(/manipulation\\/request/)).toEqual(["services/apiClient.ts"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 216 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 217 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 218 | it("sends manipulation requests only for an explicit robot through the robot-scoped client", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 219 | expect(using(/\\bapi\\.manipulation\\(/).sort()).toEqual(["components/manipulation/ManipPanels.tsx", "hooks/useRobotManipulation.ts"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 220 | expect(code("components/manipulation/ManipPanels.tsx")).toMatch(/api\\.manipulation\\(commandRobot\\)/); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 221 | expect(code("components/manipulation/ManipPanels.tsx")).not.toMatch(/api\\.manipulation\\(\\s*["'`]/); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 222 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 | it("offers a request control only for an action the robot offers in the selected mode", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 225 | expect(code("components/manipulation/ManipPanels.tsx")).toMatch(/snapshot\\.commands\\.supported && mode !== null && a\\.modes\\.includes\\(mode\\)/); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 226 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 227 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 229 | describe("AI page (Stage 28)", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 230 | const aiFiles = files.filter( | Assignment / declaration | Sets or initializes state with const aiFiles = files.filter(. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 231 | (f) =&gt; f.startsWith("components/ai/") \|\| ["pages/AiPage.tsx", "services/robotTasks.ts", "hooks/useRobotAi.ts", "stores/aiStore.ts"].includes(f), | Call, signature or argument list | Uses f.startsWith in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | f.startsWith |
| 232 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | it("reads only common AI context, tasks and conversation; knows no robot, SDK or provider", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 235 | expect(aiFiles.length).toBeGreaterThanOrEqual(5); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 236 | for (const f of aiFiles) { | Branch, loop or handler | Controls the following block with for (const f of aiFiles) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 237 | expect(code(f), f).not.toMatch(/useSensorView\|useLiveView\|DashboardSnapshot\|robot_state\|useMotions\|api\\.motions\|api\\.teleop\|api\\.manipulation\|api\\.navigation/); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 238 | expect(code(f), f).not.toMatch(/booster\|unitree\|\\bT2\\b\|\\bR1\\b\|sdk_call\|ChangeMode\|LowCmd\|openai\|anthropic\|ollama\|gpt-\|apiKey\|api_key/i); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 239 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 240 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 241 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 242 | it("can never request physical execution or change the physical policy", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 243 | for (const f of aiFiles) expect(code(f), f).not.toMatch(/["']physical["']\|policy_enabled\|hardware_accept\|physical_enabled/); | Branch, loop or handler | Controls the following block with for (const f of aiFiles) expect(code(f), f).not.toMatch(/["']physical["']\|policy_enabled\|hardware_accept\|physical_enabled/);. | Can change which calls and state updates execute. | Enclosing implementation |
| 244 | expect(code("services/robotTasks.ts")).toMatch(/type TaskMode = "dry_run" \\\| "simulate";/); | Assignment / declaration | Sets or initializes state with expect(code("services/robotTasks.ts")).toMatch(/type TaskMode = "dry_run" \\\| "simulate";/);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 245 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 | it("sends AI task commands only for an explicit robot through the robot-scoped client", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 248 | expect(using(/\\bapi\\.ai\\(/).sort()).toEqual(["components/ai/AiPanels.tsx", "hooks/useRobotAi.ts"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 249 | expect(code("components/ai/AiPanels.tsx")).not.toMatch(/api\\.ai\\(\\s*["'`]/); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 250 | expect(using(/ai\\/tasks\|ai\\/context\|ai\\/conversation/)).toEqual(["services/apiClient.ts"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 251 | expect(using(/\\/api\\/ai\\/state/)).toEqual([]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 252 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 253 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 254 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 255 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 256 | describe("Replay page (Stage 29)", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 257 | const replayFiles = files.filter( | Assignment / declaration | Sets or initializes state with const replayFiles = files.filter(. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 258 | (f) =&gt; f.startsWith("components/replay/") \|\| ["pages/ReplayPage.tsx", "services/replayPlayer.ts", "hooks/useReplay.ts", "stores/replayStore.ts", "utils/replayTimeline.ts"].includes(f), | Call, signature or argument list | Uses f.startsWith in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | f.startsWith |
| 259 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 260 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 261 | it("has no command path: no teleop, motion, manipulation, navigation or AI client", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 262 | expect(replayFiles.length).toBeGreaterThanOrEqual(6); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 263 | for (const f of replayFiles) { | Branch, loop or handler | Controls the following block with for (const f of replayFiles) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 264 | expect(code(f), f).not.toMatch(/api\\.(teleop\|motions\|manipulation\|navigation\|ai)\\b\|useKeyboardTeleop\|sendGoal\|sendManipulation\|runTask\|proposeTask\|requestMotion/); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 265 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 266 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 | it("never writes or reads live state: no live, health, runtime or robot-scoped store, no telemetry socket", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 269 | for (const f of replayFiles) { | Branch, loop or handler | Controls the following block with for (const f of replayFiles) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 270 | expect(code(f), f).not.toMatch(/useTelemetryStore\|useHealthStore\|useSensorStore\|useNavigationStore\|useManipulationStore\|useAi\\w*Store\|createRobotScopedStore\|telemetrySocket\|useLiveView\|useSensorView/); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 271 | // A session belongs to the robot that recorded it: the active selection is never read. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 272 | expect(code(f), f).not.toMatch(/useActiveRobotId\|useRobotIdentity\|s\\.active\\b/); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 273 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 274 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 275 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 276 | it("reads replay data only through the replay client", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 277 | expect(using(/\\bapi\\.replay\\./).sort()).toEqual(["components/replay/ReplayPanels.tsx", "services/replayPlayer.ts"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 278 | expect(using(/\\/api\\/replay\\//)).toEqual(["services/apiClient.ts"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 279 | expect(code("services/replayPlayer.ts")).not.toMatch(/\\bpost\\b\|method:/); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 280 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 281 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 282 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 283 | describe("Logs page (Stage 30)", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 284 | const logFiles = files.filter( | Assignment / declaration | Sets or initializes state with const logFiles = files.filter(. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 285 | (f) =&gt; f.startsWith("components/logs/") \|\| ["pages/LogsPage.tsx", "services/logsQuery.ts", "hooks/useLogs.ts", "stores/logsStore.ts"].includes(f), | Call, signature or argument list | Uses f.startsWith in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | f.startsWith |
| 286 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 287 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 288 | it("never renders log text as markup", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 289 | expect(logFiles.length).toBeGreaterThanOrEqual(5); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 290 | expect(using(/dangerouslySetInnerHTML\|innerHTML\\s*=/)).toEqual([]); | Assignment / declaration | Sets or initializes state with expect(using(/dangerouslySetInnerHTML\|innerHTML\\s*=/)).toEqual([]);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 291 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 292 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 293 | it("never infers ownership from the active robot and sends no command", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 294 | for (const f of logFiles) { | Branch, loop or handler | Controls the following block with for (const f of logFiles) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 295 | expect(code(f), f).not.toMatch(/useActiveRobotId\|s\\.active\\b\|robot_id\\s*[:=][^,;\\n]*active/); | Assignment / declaration | Sets or initializes state with expect(code(f), f).not.toMatch(/useActiveRobotId\|s\\.active\\b\|robot_id\\s*[:=][^,;\\n]*active/);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 296 | expect(code(f), f).not.toMatch(/api\\.(teleop\|motions\|manipulation\|navigation\|ai)\\b\|\\bpost&lt;/); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 297 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 298 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 299 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 300 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 301 | describe("Settings page (Stage 31)", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 302 | const settingsFiles = files.filter( | Assignment / declaration | Sets or initializes state with const settingsFiles = files.filter(. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 303 | (f) =&gt; f.startsWith("components/settings/") \|\| ["pages/SettingsPage.tsx", "services/configActions.ts", "hooks/useConfigSchema.ts", "stores/configStore.ts"].includes(f), | Call, signature or argument list | Uses f.startsWith in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | f.startsWith |
| 304 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 305 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 306 | it("is schema-driven: no robot identity, topic or limit written into the page", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 307 | expect(settingsFiles.length).toBeGreaterThanOrEqual(5); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 308 | for (const f of settingsFiles) { | Branch, loop or handler | Controls the following block with for (const f of settingsFiles) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 309 | expect(code(f), f).not.toMatch(/T2 · 31 DoF\|booster\|unitree\|\\/low_state\|vx_max\|robot_variant\|useRobotConfig\|s\\.config\\b/i); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 310 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 311 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 312 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 313 | it("offers no physical-enable, acceptance, arming or safety-bypass control", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 314 | for (const f of settingsFiles) expect(code(f), f).not.toMatch(/enable physical\|physical_enable\|hardware accepted\|arm robot\|initiali[sz]e robot\|bypass/i); | Branch, loop or handler | Controls the following block with for (const f of settingsFiles) expect(code(f), f).not.toMatch(/enable physical\|physical_enable\|hardware accepted\|arm robot\|initiali[sz]e ro…. | Can change which calls and state updates execute. | Enclosing implementation |
| 315 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 316 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 317 | it("changes configuration only through the configuration client", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 318 | expect(using(/\\bapi\\.configChange\\(/)).toEqual(["services/configActions.ts"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 319 | expect(using(/\\/api\\/config\\/values/)).toEqual(["services/apiClient.ts"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 320 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 321 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 322 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 323 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 324 | describe("Configuration persistence UI (Stage 32)", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 325 | it("applies an import only through an explicit action, never from the preview", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 326 | expect(using(/\\bapi\\.configImportApply\\(/)).toEqual(["services/configActions.ts"]); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 327 | const preview = code("services/configActions.ts").split("export async function previewImport")[1]!.split("export function")[0]!; | Assignment / declaration | Sets or initializes state with const preview = code("services/configActions.ts").split("export async function previewImport")[1]!.split("export function")[0]!;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 328 | expect(preview).not.toMatch(/configImportApply\|configChange\|configRollback/); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 329 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 330 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-db9ef0e5e7d351"></a>

#### 10.449 Booster_T2/dashboard/frontend/src/components/AvailabilitySummary.tsx

- Package and format — · tsx · browser / Node.js build. 76 lines.
- Role AvailabilitySummary — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import type { ReactNode } from "react";
    2  import { Icon, type IconName } from "@/components/Icon";
    3  import { StatusBadge } from "@/components/StatusBadge";
    4  import type { RobotHealthSnapshot } from "@/types/health";
    5  import type { CapabilityAvailability } from "@/utils/capabilityAvailability";
    6  import { telemetrySummary } from "@/utils/overview";
    7  import { titleLabel } from "@/utils/status";
    8  
    9  export function AvailabilityItem({ label, state, text, detail, icon }: { label: string; state: string; text?: string; detail: string; icon?: IconName }) {
   10    return (
   11      <div className="tavail__item" title={detail}>
   12        {icon && (
   13          <span className="tavail__icon" aria-hidden>
   14            <Icon name={icon} size={20} />
   15          </span>
   16        )}
   17        <div className="tavail__body">
   18          <span className="tavail__label">{label}</span>
   19          <StatusBadge state={state} label={(text ?? state.replace(/_/g, " ")).toUpperCase()} variant="solid" size="sm" />
   20          <span className="tavail__detail">{detail}</span>
   21        </div>
   22      </div>
   23    );
   24  }
   25  
   26  /**
   27   * Availability summary of one command capability (Teleop since Stage 13,
   28   * Motions since Stage 15): the headline state and why, then connection,
   29   * runtime and telemetry from the shared Stage 10/11 health, then the page's
   30   * own items (`children`). Nothing is computed here.
   31   */
   32  export function AvailabilitySummary({
   33    title,
   34    availability,
   35    health,
   36    sinceReadMs,
   37    builtIns = ["connection", "runtime", "telemetry"],
   38    children,
   39  }: {
   40    title: string;
   41    availability: CapabilityAvailability;
   42    health: RobotHealthSnapshot | null;
   43    sinceReadMs: number;
   44    /** Which shared health items to show before the page's own (all by default). */
   45    builtIns?: ("connection" | "runtime" | "telemetry")[];
   46    children?: ReactNode;
   47  }) {
   48    const r = health?.runtime ?? null;
   49    const telemetry = r ? telemetrySummary(r, sinceReadMs) : null;
   50    return (
   51      <section className={`tavail tone-${availability.tone}`} aria-label={`${title} availability`}>
   52        <div className="tavail__head" title={availability.reason}>
   53          <span className="tavail__icon" aria-hidden>
   54            <Icon name="state" size={20} />
   55          </span>
   56          <div className="tavail__body">
   57            <div className="tavail__title-row">
   58              <span className="tavail__title">{title}</span>
   59              <StatusBadge state={availability.state} tone={availability.tone} label={availability.label.toUpperCase()} variant="solid" size="sm" />
   60            </div>
   61            <p className="tavail__reason" role="status">
   62              {availability.reason}
   63            </p>
   64          </div>
   65        </div>
   66        {r && telemetry && (
   67          <div className="tavail__items">
   68            {builtIns.includes("connection") && <AvailabilityItem icon="network" label="Connection" state={r.connection_state} text={titleLabel(r.connection_state)} detail={r.hops.map((h) => `${h.label}: ${titleLabel(h.state)}`).join(" · ") || "No hops reported"} />}
   69            {builtIns.includes("runtime") && <AvailabilityItem icon="replay" label="Runtime" state={r.runtime_state} detail={r.detail} />}
   70            {builtIns.includes("telemetry") && <AvailabilityItem icon="telemetry" label="Telemetry" state={telemetry.state} detail={telemetry.detail} />}
   71            {children}
   72          </div>
   73        )}
   74      </section>
   75    );
   76  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import type { ReactNode } from "react"; | Statement / continuation | Contributes import type { ReactNode } from "react"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import { Icon, type IconName } from "@/components/Icon"; | Statement / continuation | Contributes import { Icon, type IconName } from "@/components/Icon"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | import { StatusBadge } from "@/components/StatusBadge"; | Statement / continuation | Contributes import { StatusBadge } from "@/components/StatusBadge"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | import type { RobotHealthSnapshot } from "@/types/health"; | Statement / continuation | Contributes import type { RobotHealthSnapshot } from "@/types/health"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | import type { CapabilityAvailability } from "@/utils/capabilityAvailability"; | Statement / continuation | Contributes import type { CapabilityAvailability } from "@/utils/capabilityAvailability"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | import { telemetrySummary } from "@/utils/overview"; | Statement / continuation | Contributes import { telemetrySummary } from "@/utils/overview"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | import { titleLabel } from "@/utils/status"; | Statement / continuation | Contributes import { titleLabel } from "@/utils/status"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | export function AvailabilityItem({ label, state, text, detail, icon }: { label: string; state: string; text?: string; detail: string; icon?: IconName }) { | Type, namespace or function declaration | Introduces export function AvailabilityItem({ label, state, text, detail, icon }: { label: string; state: string; text?: string; detail: string; icon?: Ico…. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 11 | &lt;div className="tavail__item" title={detail}&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="tavail__item" title={detail}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 | {icon && ( | Statement / continuation | Contributes {icon && ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | &lt;span className="tavail__icon" aria-hidden&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="tavail__icon" aria-hidden&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | &lt;Icon name={icon} size={20} /&gt; | Assignment / declaration | Sets or initializes state with &lt;Icon name={icon} size={20} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 16 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | &lt;div className="tavail__body"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="tavail__body"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | &lt;span className="tavail__label"&gt;{label}&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="tavail__label"&gt;{label}&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | &lt;StatusBadge state={state} label={(text ?? state.replace(/_/g, " ")).toUpperCase()} variant="solid" size="sm" /&gt; | Assignment / declaration | Sets or initializes state with &lt;StatusBadge state={state} label={(text ?? state.replace(/_/g, " ")).toUpperCase()} variant="solid" size="sm" /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 20 | &lt;span className="tavail__detail"&gt;{detail}&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="tavail__detail"&gt;{detail}&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 22 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 23 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 27 | * Availability summary of one command capability (Teleop since Stage 13, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 28 | * Motions since Stage 15): the headline state and why, then connection, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 29 | * runtime and telemetry from the shared Stage 10/11 health, then the page's | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 30 | * own items (`children`). Nothing is computed here. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 31 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 32 | export function AvailabilitySummary({ | Type, namespace or function declaration | Introduces export function AvailabilitySummary({. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 33 | title, | Statement / continuation | Contributes title, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | availability, | Statement / continuation | Contributes availability, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | health, | Statement / continuation | Contributes health, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | sinceReadMs, | Statement / continuation | Contributes sinceReadMs, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | builtIns = ["connection", "runtime", "telemetry"], | Assignment / declaration | Sets or initializes state with builtIns = ["connection", "runtime", "telemetry"],. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | children, | Statement / continuation | Contributes children, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | }: { | Statement / continuation | Contributes }: { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | title: string; | Statement / continuation | Contributes title: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | availability: CapabilityAvailability; | Statement / continuation | Contributes availability: CapabilityAvailability; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | health: RobotHealthSnapshot \| null; | Statement / continuation | Contributes health: RobotHealthSnapshot \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | sinceReadMs: number; | Statement / continuation | Contributes sinceReadMs: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | /** Which shared health items to show before the page's own (all by default). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 45 | builtIns?: ("connection" \| "runtime" \| "telemetry")[]; | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 46 | children?: ReactNode; | Statement / continuation | Contributes children?: ReactNode; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | }) { | Statement / continuation | Contributes }) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | const r = health?.runtime ?? null; | Assignment / declaration | Sets or initializes state with const r = health?.runtime ?? null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 | const telemetry = r ? telemetrySummary(r, sinceReadMs) : null; | Assignment / declaration | Sets or initializes state with const telemetry = r ? telemetrySummary(r, sinceReadMs) : null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 51 | &lt;section className={`tavail tone-${availability.tone}`} aria-label={`${title} availability`}&gt; | Assignment / declaration | Sets or initializes state with &lt;section className={`tavail tone-${availability.tone}`} aria-label={`${title} availability`}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 | &lt;div className="tavail__head" title={availability.reason}&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="tavail__head" title={availability.reason}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 53 | &lt;span className="tavail__icon" aria-hidden&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="tavail__icon" aria-hidden&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 | &lt;Icon name="state" size={20} /&gt; | Assignment / declaration | Sets or initializes state with &lt;Icon name="state" size={20} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 56 | &lt;div className="tavail__body"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="tavail__body"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 57 | &lt;div className="tavail__title-row"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="tavail__title-row"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 | &lt;span className="tavail__title"&gt;{title}&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="tavail__title"&gt;{title}&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 59 | &lt;StatusBadge state={availability.state} tone={availability.tone} label={availability.label.toUpperCase()} variant="solid" size="sm" /&gt; | Assignment / declaration | Sets or initializes state with &lt;StatusBadge state={availability.state} tone={availability.tone} label={availability.label.toUpperCase()} variant="solid" size="sm" /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 60 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 61 | &lt;p className="tavail__reason" role="status"&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="tavail__reason" role="status"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 62 | {availability.reason} | Statement / continuation | Contributes {availability.reason} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | &lt;/p&gt; | JSX or markup | Contributes &lt;/p&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 64 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 65 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 66 | {r && telemetry && ( | Statement / continuation | Contributes {r && telemetry && ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | &lt;div className="tavail__items"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="tavail__items"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 68 | {builtIns.includes("connection") && &lt;AvailabilityItem icon="network" label="Connection" state={r.connection_state} text={titleLabel(r.connection_state)} detail={r.hops.map((h) =&gt; `${h.label}: ${titleLabel(h.state)}`).join(" · ") \|\| "No hops reported"} /&gt;} | Assignment / declaration | Sets or initializes state with {builtIns.includes("connection") && &lt;AvailabilityItem icon="network" label="Connection" state={r.connection_state} text={titleLabel(r.connection…. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 69 | {builtIns.includes("runtime") && &lt;AvailabilityItem icon="replay" label="Runtime" state={r.runtime_state} detail={r.detail} /&gt;} | Assignment / declaration | Sets or initializes state with {builtIns.includes("runtime") && &lt;AvailabilityItem icon="replay" label="Runtime" state={r.runtime_state} detail={r.detail} /&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 70 | {builtIns.includes("telemetry") && &lt;AvailabilityItem icon="telemetry" label="Telemetry" state={telemetry.state} detail={telemetry.detail} /&gt;} | Assignment / declaration | Sets or initializes state with {builtIns.includes("telemetry") && &lt;AvailabilityItem icon="telemetry" label="Telemetry" state={telemetry.state} detail={telemetry.detail} /&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 71 | {children} | Statement / continuation | Contributes {children} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 73 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | &lt;/section&gt; | JSX or markup | Contributes &lt;/section&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 75 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-f67b4b8e5f873a"></a>

#### 10.450 Booster_T2/dashboard/frontend/src/components/BoolIndicator.tsx

- Package and format — · tsx · browser / Node.js build. 42 lines.
- Role BoolIndicator — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import type { Tone } from "@/utils/status";
    2  import { StatusDot } from "./StatusDot";
    3  
    4  interface BoolIndicatorProps {
    5    label: string;
    6    value: boolean | null | undefined;
    7    trueText?: string;
    8    falseText?: string;
    9    trueTone?: Tone;
   10    falseTone?: Tone;
   11    stale?: boolean;
   12    hint?: string;
   13    /** Secondary line under the value, e.g. "(120 ms)". */
   14    sub?: string;
   15  }
   16  
   17  /** Label + "● VALUE" row; null renders N/A, stale renders STALE. */
   18  export function BoolIndicator({
   19    label,
   20    value,
   21    trueText = "YES",
   22    falseText = "NO",
   23    trueTone = "ok",
   24    falseTone = "neutral",
   25    stale,
   26    hint,
   27    sub,
   28  }: BoolIndicatorProps) {
   29    let dot;
   30    if (value === null || value === undefined) dot = <StatusDot state="UNAVAILABLE" />;
   31    else if (stale) dot = <StatusDot state="STALE" label="STALE" />;
   32    else dot = <StatusDot state={null} tone={value ? trueTone : falseTone} label={value ? trueText : falseText} strong />;
   33    return (
   34      <div className="flag" title={hint}>
   35        <span className="flag__label">{label}</span>
   36        <span className="flag__value">
   37          {dot}
   38          {sub && <span className="flag__sub mono">{sub}</span>}
   39        </span>
   40      </div>
   41    );
   42  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import type { Tone } from "@/utils/status"; | Statement / continuation | Contributes import type { Tone } from "@/utils/status"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import { StatusDot } from "./StatusDot"; | Statement / continuation | Contributes import { StatusDot } from "./StatusDot"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | interface BoolIndicatorProps { | Type, namespace or function declaration | Introduces interface BoolIndicatorProps {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 5 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | value: boolean \| null \| undefined; | Statement / continuation | Contributes value: boolean \| null \| undefined; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | trueText?: string; | Statement / continuation | Contributes trueText?: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | falseText?: string; | Statement / continuation | Contributes falseText?: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | trueTone?: Tone; | Statement / continuation | Contributes trueTone?: Tone; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | falseTone?: Tone; | Statement / continuation | Contributes falseTone?: Tone; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | stale?: boolean; | Statement / continuation | Contributes stale?: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | hint?: string; | Statement / continuation | Contributes hint?: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | /** Secondary line under the value, e.g. "(120 ms)". */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 | sub?: string; | Statement / continuation | Contributes sub?: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | /** Label + "● VALUE" row; null renders N/A, stale renders STALE. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 | export function BoolIndicator({ | Type, namespace or function declaration | Introduces export function BoolIndicator({. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 19 | label, | Statement / continuation | Contributes label, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | value, | Statement / continuation | Contributes value, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | trueText = "YES", | Assignment / declaration | Sets or initializes state with trueText = "YES",. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | falseText = "NO", | Assignment / declaration | Sets or initializes state with falseText = "NO",. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | trueTone = "ok", | Assignment / declaration | Sets or initializes state with trueTone = "ok",. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 | falseTone = "neutral", | Assignment / declaration | Sets or initializes state with falseTone = "neutral",. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 | stale, | Statement / continuation | Contributes stale, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | hint, | Statement / continuation | Contributes hint, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | sub, | Statement / continuation | Contributes sub, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | }: BoolIndicatorProps) { | Statement / continuation | Contributes }: BoolIndicatorProps) { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | let dot; | Statement / continuation | Contributes let dot; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | if (value === null \|\| value === undefined) dot = &lt;StatusDot state="UNAVAILABLE" /&gt;; | Branch, loop or handler | Controls the following block with if (value === null \|\| value === undefined) dot = &lt;StatusDot state="UNAVAILABLE" /&gt;;. | Can change which calls and state updates execute. | Enclosing implementation |
| 31 | else if (stale) dot = &lt;StatusDot state="STALE" label="STALE" /&gt;; | Branch, loop or handler | Controls the following block with else if (stale) dot = &lt;StatusDot state="STALE" label="STALE" /&gt;;. | Can change which calls and state updates execute. | Enclosing implementation |
| 32 | else dot = &lt;StatusDot state={null} tone={value ? trueTone : falseTone} label={value ? trueText : falseText} strong /&gt;; | Branch, loop or handler | Controls the following block with else dot = &lt;StatusDot state={null} tone={value ? trueTone : falseTone} label={value ? trueText : falseText} strong /&gt;;. | Can change which calls and state updates execute. | Enclosing implementation |
| 33 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 34 | &lt;div className="flag" title={hint}&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="flag" title={hint}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | &lt;span className="flag__label"&gt;{label}&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="flag__label"&gt;{label}&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | &lt;span className="flag__value"&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="flag__value"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | {dot} | Statement / continuation | Contributes {dot} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | {sub && &lt;span className="flag__sub mono"&gt;{sub}&lt;/span&gt;} | Assignment / declaration | Sets or initializes state with {sub && &lt;span className="flag__sub mono"&gt;{sub}&lt;/span&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 40 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 41 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-1505b0b81d99b7"></a>

#### 10.451 Booster_T2/dashboard/frontend/src/components/CapabilityCard.tsx

- Package and format — · tsx · browser / Node.js build. 33 lines.
- Role CapabilityCard — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import type { CapabilityStatus } from "@/types/api";
    2  import { stateLabel } from "@/utils/status";
    3  import { Icon, type IconName } from "./Icon";
    4  import { StatusDot } from "./StatusDot";
    5  
    6  const ICON: Record<string, IconName> = {
    7    locomotion: "locomotion",
    8    posture: "posture",
    9    builtin_action: "builtin_action",
   10    head: "head",
   11    arms: "arms",
   12    gripper: "gripper",
   13    dexterous_hand: "dexterous_hand",
   14    perception: "perception",
   15    navigation: "map_pin",
   16    voice: "voice",
   17    ai: "ai",
   18  };
   19  
   20  export function CapabilityCard({ capability, frozen }: { capability: CapabilityStatus; frozen?: boolean }) {
   21    const state = frozen ? "STALE" : capability.state;
   22    return (
   23      <div className="tile tile--compact" title={capability.detail}>
   24        <span className="tile__icon">
   25          <Icon name={ICON[capability.key] ?? "telemetry"} size={22} strokeWidth={1.6} />
   26        </span>
   27        <span className="tile__body">
   28          <span className="tile__label">{capability.label}</span>
   29          <StatusDot state={state} label={stateLabel(state)} />
   30        </span>
   31      </div>
   32    );
   33  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import type { CapabilityStatus } from "@/types/api"; | Statement / continuation | Contributes import type { CapabilityStatus } from "@/types/api"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import { stateLabel } from "@/utils/status"; | Statement / continuation | Contributes import { stateLabel } from "@/utils/status"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | import { Icon, type IconName } from "./Icon"; | Statement / continuation | Contributes import { Icon, type IconName } from "./Icon"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | import { StatusDot } from "./StatusDot"; | Statement / continuation | Contributes import { StatusDot } from "./StatusDot"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | const ICON: Record&lt;string, IconName&gt; = { | Assignment / declaration | Sets or initializes state with const ICON: Record&lt;string, IconName&gt; = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 7 | locomotion: "locomotion", | Statement / continuation | Contributes locomotion: "locomotion", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | posture: "posture", | Statement / continuation | Contributes posture: "posture", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | builtin_action: "builtin_action", | Statement / continuation | Contributes builtin_action: "builtin_action", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | head: "head", | Statement / continuation | Contributes head: "head", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | arms: "arms", | Statement / continuation | Contributes arms: "arms", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | gripper: "gripper", | Statement / continuation | Contributes gripper: "gripper", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | dexterous_hand: "dexterous_hand", | Statement / continuation | Contributes dexterous_hand: "dexterous_hand", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | perception: "perception", | Statement / continuation | Contributes perception: "perception", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | navigation: "map_pin", | Statement / continuation | Contributes navigation: "map_pin", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | voice: "voice", | Statement / continuation | Contributes voice: "voice", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | ai: "ai", | Statement / continuation | Contributes ai: "ai", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | export function CapabilityCard({ capability, frozen }: { capability: CapabilityStatus; frozen?: boolean }) { | Type, namespace or function declaration | Introduces export function CapabilityCard({ capability, frozen }: { capability: CapabilityStatus; frozen?: boolean }) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 21 | const state = frozen ? "STALE" : capability.state; | Assignment / declaration | Sets or initializes state with const state = frozen ? "STALE" : capability.state;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 23 | &lt;div className="tile tile--compact" title={capability.detail}&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="tile tile--compact" title={capability.detail}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 | &lt;span className="tile__icon"&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="tile__icon"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 | &lt;Icon name={ICON[capability.key] ?? "telemetry"} size={22} strokeWidth={1.6} /&gt; | Assignment / declaration | Sets or initializes state with &lt;Icon name={ICON[capability.key] ?? "telemetry"} size={22} strokeWidth={1.6} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 27 | &lt;span className="tile__body"&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="tile__body"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 | &lt;span className="tile__label"&gt;{capability.label}&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="tile__label"&gt;{capability.label}&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 | &lt;StatusDot state={state} label={stateLabel(state)} /&gt; | Assignment / declaration | Sets or initializes state with &lt;StatusDot state={state} label={stateLabel(state)} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 31 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 32 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-84ab406e3b5eff"></a>

#### 10.452 Booster_T2/dashboard/frontend/src/components/CapabilityStateBadge.test.tsx

- Package and format — · tsx · browser / Node.js build. 28 lines.
- Role CapabilityStateBadge.test — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import { renderToStaticMarkup } from "react-dom/server";
    2  import { describe, expect, it } from "vitest";
    3  import { CAPABILITY_UI_STATES, type CapabilityUiState } from "@/types/uiStates";
    4  import { CapabilityStateBadge } from "./CapabilityStateBadge";
    5  
    6  describe("CapabilityStateBadge", () => {
    7    it("renders every locked capability state with its label and description", () => {
    8      for (const state of Object.keys(CAPABILITY_UI_STATES) as CapabilityUiState[]) {
    9        const html = renderToStaticMarkup(<CapabilityStateBadge state={state} />);
   10        expect(html).toContain(CAPABILITY_UI_STATES[state].label.toUpperCase());
   11        expect(html).toContain(`title="${CAPABILITY_UI_STATES[state].description}"`);
   12      }
   13    });
   14  
   15    it("keeps unsupported, integration pending and dry run visually distinct", () => {
   16      const tone = (state: CapabilityUiState) =>
   17        /tone-(\w+)/.exec(renderToStaticMarkup(<CapabilityStateBadge state={state} />))?.[1];
   18      expect(tone("UNSUPPORTED")).toBe("neutral");
   19      expect(tone("INTEGRATION_PENDING")).toBe("pending");
   20      expect(tone("DRY_RUN")).toBe("dryrun");
   21      expect(tone("AVAILABLE")).toBe("ok");
   22    });
   23  
   24    it("appends extra detail to the tooltip", () => {
   25      const html = renderToStaticMarkup(<CapabilityStateBadge state="UNSUPPORTED" detail="No LiDAR on this robot" />);
   26      expect(html).toContain("No LiDAR on this robot");
   27    });
   28  });
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import { renderToStaticMarkup } from "react-dom/server"; | Statement / continuation | Contributes import { renderToStaticMarkup } from "react-dom/server"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import { describe, expect, it } from "vitest"; | Statement / continuation | Contributes import { describe, expect, it } from "vitest"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | import { CAPABILITY_UI_STATES, type CapabilityUiState } from "@/types/uiStates"; | Statement / continuation | Contributes import { CAPABILITY_UI_STATES, type CapabilityUiState } from "@/types/uiStates"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | import { CapabilityStateBadge } from "./CapabilityStateBadge"; | Statement / continuation | Contributes import { CapabilityStateBadge } from "./CapabilityStateBadge"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | describe("CapabilityStateBadge", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 7 | it("renders every locked capability state with its label and description", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 8 | for (const state of Object.keys(CAPABILITY_UI_STATES) as CapabilityUiState[]) { | Branch, loop or handler | Controls the following block with for (const state of Object.keys(CAPABILITY_UI_STATES) as CapabilityUiState[]) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 9 | const html = renderToStaticMarkup(&lt;CapabilityStateBadge state={state} /&gt;); | Assignment / declaration | Sets or initializes state with const html = renderToStaticMarkup(&lt;CapabilityStateBadge state={state} /&gt;);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 | expect(html).toContain(CAPABILITY_UI_STATES[state].label.toUpperCase()); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 11 | expect(html).toContain(`title="${CAPABILITY_UI_STATES[state].description}"`); | Assignment / declaration | Sets or initializes state with expect(html).toContain(`title="${CAPABILITY_UI_STATES[state].description}"`);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | it("keeps unsupported, integration pending and dry run visually distinct", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 16 | const tone = (state: CapabilityUiState) =&gt; | Assignment / declaration | Sets or initializes state with const tone = (state: CapabilityUiState) =&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | /tone-(\\w+)/.exec(renderToStaticMarkup(&lt;CapabilityStateBadge state={state} /&gt;))?.[1]; | Assignment / declaration | Sets or initializes state with /tone-(\\w+)/.exec(renderToStaticMarkup(&lt;CapabilityStateBadge state={state} /&gt;))?.[1];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | expect(tone("UNSUPPORTED")).toBe("neutral"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 19 | expect(tone("INTEGRATION_PENDING")).toBe("pending"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 20 | expect(tone("DRY_RUN")).toBe("dryrun"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 21 | expect(tone("AVAILABLE")).toBe("ok"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 22 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | it("appends extra detail to the tooltip", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 25 | const html = renderToStaticMarkup(&lt;CapabilityStateBadge state="UNSUPPORTED" detail="No LiDAR on this robot" /&gt;); | Assignment / declaration | Sets or initializes state with const html = renderToStaticMarkup(&lt;CapabilityStateBadge state="UNSUPPORTED" detail="No LiDAR on this robot" /&gt;);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | expect(html).toContain("No LiDAR on this robot"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 27 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-0c1965297804b9"></a>

#### 10.453 Booster_T2/dashboard/frontend/src/components/CapabilityStateBadge.tsx

- Package and format — · tsx · browser / Node.js build. 22 lines.
- Role CapabilityStateBadge — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import { CAPABILITY_UI_STATES, type CapabilityUiState } from "@/types/uiStates";
    2  import { StatusBadge } from "./StatusBadge";
    3  
    4  interface CapabilityStateBadgeProps {
    5    state: CapabilityUiState;
    6    size?: "sm" | "md";
    7    /** Extra context appended to the standard description in the tooltip. */
    8    detail?: string;
    9  }
   10  
   11  /** The one way to show a Stage 01 capability state (available, unsupported, ...). */
   12  export function CapabilityStateBadge({ state, size = "sm", detail }: CapabilityStateBadgeProps) {
   13    const { label, description } = CAPABILITY_UI_STATES[state];
   14    return (
   15      <StatusBadge
   16        state={state}
   17        label={label.toUpperCase()}
   18        size={size}
   19        title={detail ? `${description}. ${detail}` : description}
   20      />
   21    );
   22  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import { CAPABILITY_UI_STATES, type CapabilityUiState } from "@/types/uiStates"; | Statement / continuation | Contributes import { CAPABILITY_UI_STATES, type CapabilityUiState } from "@/types/uiStates"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import { StatusBadge } from "./StatusBadge"; | Statement / continuation | Contributes import { StatusBadge } from "./StatusBadge"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | interface CapabilityStateBadgeProps { | Type, namespace or function declaration | Introduces interface CapabilityStateBadgeProps {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 5 | state: CapabilityUiState; | Statement / continuation | Contributes state: CapabilityUiState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | size?: "sm" \| "md"; | Statement / continuation | Contributes size?: "sm" \| "md"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | /** Extra context appended to the standard description in the tooltip. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | detail?: string; | Statement / continuation | Contributes detail?: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | /** The one way to show a Stage 01 capability state (available, unsupported, ...). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 12 | export function CapabilityStateBadge({ state, size = "sm", detail }: CapabilityStateBadgeProps) { | Type, namespace or function declaration | Introduces export function CapabilityStateBadge({ state, size = "sm", detail }: CapabilityStateBadgeProps) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 13 | const { label, description } = CAPABILITY_UI_STATES[state]; | Assignment / declaration | Sets or initializes state with const { label, description } = CAPABILITY_UI_STATES[state];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 15 | &lt;StatusBadge | JSX or markup | Contributes &lt;StatusBadge to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 16 | state={state} | Assignment / declaration | Sets or initializes state with state={state}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | label={label.toUpperCase()} | Assignment / declaration | Sets or initializes state with label={label.toUpperCase()}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | size={size} | Assignment / declaration | Sets or initializes state with size={size}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | title={detail ? `${description}. ${detail}` : description} | Assignment / declaration | Sets or initializes state with title={detail ? `${description}. ${detail}` : description}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 20 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-d0d9adeeca61df"></a>

#### 10.454 Booster_T2/dashboard/frontend/src/components/ConnectionIndicator.tsx

- Package and format — · tsx · browser / Node.js build. 29 lines.
- Role ConnectionIndicator — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import { titleLabel, toneFor, type Tone } from "@/utils/status";
    2  import { Icon, type IconName } from "./Icon";
    3  
    4  interface ConnectionIndicatorProps {
    5    label: string;
    6    icon: IconName;
    7    state: string;
    8    detail?: string;
    9    tone?: Tone;
   10  }
   11  
   12  /** Top bar link item: icon, label and "● State". */
   13  export function ConnectionIndicator({ label, icon, state, detail, tone }: ConnectionIndicatorProps) {
   14    const t = tone ?? toneFor(state);
   15    return (
   16      <div className={`conn tone-${t}`} title={detail ? `${label}: ${detail}` : label}>
   17        <span className="conn__icon">
   18          <Icon name={icon} size={24} strokeWidth={1.6} />
   19        </span>
   20        <span className="conn__text">
   21          <span className="conn__label">{label}</span>
   22          <span className="conn__value">
   23            <span className="conn__dot" aria-hidden />
   24            {titleLabel(state)}
   25          </span>
   26        </span>
   27      </div>
   28    );
   29  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import { titleLabel, toneFor, type Tone } from "@/utils/status"; | Statement / continuation | Contributes import { titleLabel, toneFor, type Tone } from "@/utils/status"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import { Icon, type IconName } from "./Icon"; | Statement / continuation | Contributes import { Icon, type IconName } from "./Icon"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | interface ConnectionIndicatorProps { | Type, namespace or function declaration | Introduces interface ConnectionIndicatorProps {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 5 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | icon: IconName; | Statement / continuation | Contributes icon: IconName; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | state: string; | Statement / continuation | Contributes state: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | detail?: string; | Statement / continuation | Contributes detail?: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | tone?: Tone; | Statement / continuation | Contributes tone?: Tone; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | /** Top bar link item: icon, label and "● State". */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | export function ConnectionIndicator({ label, icon, state, detail, tone }: ConnectionIndicatorProps) { | Type, namespace or function declaration | Introduces export function ConnectionIndicator({ label, icon, state, detail, tone }: ConnectionIndicatorProps) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 14 | const t = tone ?? toneFor(state); | Assignment / declaration | Sets or initializes state with const t = tone ?? toneFor(state);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 16 | &lt;div className={`conn tone-${t}`} title={detail ? `${label}: ${detail}` : label}&gt; | Assignment / declaration | Sets or initializes state with &lt;div className={`conn tone-${t}`} title={detail ? `${label}: ${detail}` : label}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | &lt;span className="conn__icon"&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="conn__icon"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | &lt;Icon name={icon} size={24} strokeWidth={1.6} /&gt; | Assignment / declaration | Sets or initializes state with &lt;Icon name={icon} size={24} strokeWidth={1.6} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 20 | &lt;span className="conn__text"&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="conn__text"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 | &lt;span className="conn__label"&gt;{label}&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="conn__label"&gt;{label}&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | &lt;span className="conn__value"&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="conn__value"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | &lt;span className="conn__dot" aria-hidden /&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="conn__dot" aria-hidden /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 | {titleLabel(state)} | Call, signature or argument list | Uses titleLabel in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | titleLabel |
| 25 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 26 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 27 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 28 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-b634507d92f8a6"></a>

#### 10.455 Booster_T2/dashboard/frontend/src/components/DataAgeIndicator.tsx

- Package and format — · tsx · browser / Node.js build. 21 lines.
- Role DataAgeIndicator — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import type { DataAge } from "@/hooks/useLiveView";
    2  import { formatAge } from "@/utils/format";
    3  
    4  /** Compact freshness tag: "● 120 ms", "STALE 3.2 s", "NO DATA". */
    5  export function DataAgeIndicator({ age, label }: { age: DataAge; label?: string }) {
    6    if (!age.received) {
    7      return (
    8        <span className="age tone-neutral" title="No message received on this source yet">
    9          {label && <span className="age__label">{label}</span>}NO DATA
   10        </span>
   11      );
   12    }
   13    const tone = age.stale ? "tone-stale" : "tone-ok";
   14    return (
   15      <span className={`age ${tone}`} title={age.stale ? "Data is older than its stale threshold" : "Live data"}>
   16        {label && <span className="age__label">{label}</span>}
   17        {age.stale ? "STALE " : <span className="age__dot" aria-hidden />}
   18        <span className="mono">{formatAge(age.ageMs)}</span>
   19      </span>
   20    );
   21  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import type { DataAge } from "@/hooks/useLiveView"; | Statement / continuation | Contributes import type { DataAge } from "@/hooks/useLiveView"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import { formatAge } from "@/utils/format"; | Statement / continuation | Contributes import { formatAge } from "@/utils/format"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | /** Compact freshness tag: "● 120 ms", "STALE 3.2 s", "NO DATA". */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | export function DataAgeIndicator({ age, label }: { age: DataAge; label?: string }) { | Type, namespace or function declaration | Introduces export function DataAgeIndicator({ age, label }: { age: DataAge; label?: string }) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 6 | if (!age.received) { | Branch, loop or handler | Controls the following block with if (!age.received) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 7 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 8 | &lt;span className="age tone-neutral" title="No message received on this source yet"&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="age tone-neutral" title="No message received on this source yet"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 9 | {label && &lt;span className="age__label"&gt;{label}&lt;/span&gt;}NO DATA | Assignment / declaration | Sets or initializes state with {label && &lt;span className="age__label"&gt;{label}&lt;/span&gt;}NO DATA. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 11 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | const tone = age.stale ? "tone-stale" : "tone-ok"; | Assignment / declaration | Sets or initializes state with const tone = age.stale ? "tone-stale" : "tone-ok";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 15 | &lt;span className={`age ${tone}`} title={age.stale ? "Data is older than its stale threshold" : "Live data"}&gt; | Assignment / declaration | Sets or initializes state with &lt;span className={`age ${tone}`} title={age.stale ? "Data is older than its stale threshold" : "Live data"}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | {label && &lt;span className="age__label"&gt;{label}&lt;/span&gt;} | Assignment / declaration | Sets or initializes state with {label && &lt;span className="age__label"&gt;{label}&lt;/span&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | {age.stale ? "STALE " : &lt;span className="age__dot" aria-hidden /&gt;} | Assignment / declaration | Sets or initializes state with {age.stale ? "STALE " : &lt;span className="age__dot" aria-hidden /&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | &lt;span className="mono"&gt;{formatAge(age.ageMs)}&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="mono"&gt;{formatAge(age.ageMs)}&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 20 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-00700975456b01"></a>

#### 10.456 Booster_T2/dashboard/frontend/src/components/EmptyState.tsx

- Package and format — · tsx · browser / Node.js build. 16 lines.
- Role EmptyState — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import type { ReactNode } from "react";
    2  
    3  interface EmptyStateProps {
    4    title: string;
    5    description?: ReactNode;
    6    tone?: "neutral" | "error" | "warn";
    7  }
    8  
    9  export function EmptyState({ title, description, tone = "neutral" }: EmptyStateProps) {
   10    return (
   11      <div className={`empty tone-${tone}`}>
   12        <p className="empty__title">{title}</p>
   13        {description && <div className="empty__description">{description}</div>}
   14      </div>
   15    );
   16  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import type { ReactNode } from "react"; | Statement / continuation | Contributes import type { ReactNode } from "react"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | interface EmptyStateProps { | Type, namespace or function declaration | Introduces interface EmptyStateProps {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 | title: string; | Statement / continuation | Contributes title: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | description?: ReactNode; | Statement / continuation | Contributes description?: ReactNode; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | tone?: "neutral" \| "error" \| "warn"; | Statement / continuation | Contributes tone?: "neutral" \| "error" \| "warn"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | export function EmptyState({ title, description, tone = "neutral" }: EmptyStateProps) { | Type, namespace or function declaration | Introduces export function EmptyState({ title, description, tone = "neutral" }: EmptyStateProps) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 10 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 11 | &lt;div className={`empty tone-${tone}`}&gt; | Assignment / declaration | Sets or initializes state with &lt;div className={`empty tone-${tone}`}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 | &lt;p className="empty__title"&gt;{title}&lt;/p&gt; | Assignment / declaration | Sets or initializes state with &lt;p className="empty__title"&gt;{title}&lt;/p&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 | {description && &lt;div className="empty__description"&gt;{description}&lt;/div&gt;} | Assignment / declaration | Sets or initializes state with {description && &lt;div className="empty__description"&gt;{description}&lt;/div&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 15 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-0c8c3b9edb0bd1"></a>

#### 10.457 Booster_T2/dashboard/frontend/src/components/ErrorBoundary.tsx

- Package and format — · tsx · browser / Node.js build. 38 lines.
- Role ErrorBoundary — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import { Component, type ErrorInfo, type ReactNode } from "react";
    2  
    3  interface Props {
    4    scope: string;
    5    children: ReactNode;
    6  }
    7  
    8  interface State {
    9    error: Error | null;
   10  }
   11  
   12  /** Contains a render failure to one panel/page instead of blanking the app. */
   13  export class ErrorBoundary extends Component<Props, State> {
   14    state: State = { error: null };
   15  
   16    static getDerivedStateFromError(error: Error): State {
   17      return { error };
   18    }
   19  
   20    componentDidCatch(error: Error, info: ErrorInfo): void {
   21      console.error(`[${this.props.scope}] render error`, error, info.componentStack);
   22    }
   23  
   24    render() {
   25      if (this.state.error) {
   26        return (
   27          <div className="render-error tone-error" role="alert">
   28            <strong>{this.props.scope} failed to render.</strong>
   29            <span className="mono">{this.state.error.message}</span>
   30            <button type="button" className="btn btn--sm" onClick={() => this.setState({ error: null })}>
   31              Retry
   32            </button>
   33          </div>
   34        );
   35      }
   36      return this.props.children;
   37    }
   38  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import { Component, type ErrorInfo, type ReactNode } from "react"; | Statement / continuation | Contributes import { Component, type ErrorInfo, type ReactNode } from "react"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | interface Props { | Type, namespace or function declaration | Introduces interface Props {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 | scope: string; | Statement / continuation | Contributes scope: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | children: ReactNode; | Statement / continuation | Contributes children: ReactNode; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | interface State { | Type, namespace or function declaration | Introduces interface State {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 9 | error: Error \| null; | Statement / continuation | Contributes error: Error \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | /** Contains a render failure to one panel/page instead of blanking the app. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | export class ErrorBoundary extends Component&lt;Props, State&gt; { | Statement / continuation | Contributes export class ErrorBoundary extends Component&lt;Props, State&gt; { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | state: State = { error: null }; | Assignment / declaration | Sets or initializes state with state: State = { error: null };. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | static getDerivedStateFromError(error: Error): State { | Call, signature or argument list | Uses getDerivedStateFromError in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | getDerivedStateFromError |
| 17 | return { error }; | Control transfer | Executes return { error }; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | componentDidCatch(error: Error, info: ErrorInfo): void { | Call, signature or argument list | Uses componentDidCatch in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | componentDidCatch |
| 21 | console.error(`[${this.props.scope}] render error`, error, info.componentStack); | Call, signature or argument list | Uses console.error in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | console.error |
| 22 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | render() { | Call, signature or argument list | Uses render in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | render |
| 25 | if (this.state.error) { | Branch, loop or handler | Controls the following block with if (this.state.error) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 26 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 27 | &lt;div className="render-error tone-error" role="alert"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="render-error tone-error" role="alert"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 | &lt;strong&gt;{this.props.scope} failed to render.&lt;/strong&gt; | JSX or markup | Contributes &lt;strong&gt;{this.props.scope} failed to render.&lt;/strong&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 29 | &lt;span className="mono"&gt;{this.state.error.message}&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="mono"&gt;{this.state.error.message}&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 | &lt;button type="button" className="btn btn--sm" onClick={() =&gt; this.setState({ error: null })}&gt; | Assignment / declaration | Sets or initializes state with &lt;button type="button" className="btn btn--sm" onClick={() =&gt; this.setState({ error: null })}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | Retry | Statement / continuation | Contributes Retry to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 33 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 34 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 | return this.props.children; | Control transfer | Executes return this.props.children; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 37 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-b8d7bdffc8f479"></a>

#### 10.458 Booster_T2/dashboard/frontend/src/components/Icon.tsx

- Package and format — · tsx · browser / Node.js build. 181 lines.
- Role Icon — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  /**
    2   * Icon registry. Components refer to icons by semantic name so the icon set
    3   * can be swapped in one place. Glyphs come from lucide-react (ISC licence).
    4   */
    5  import {
    6    Activity,
    7    BatteryMedium,
    8    ArrowDown,
    9    ArrowLeft,
   10    ArrowUp,
   11    ArrowUpLeft,
   12    ArrowUpRight,
   13    Box,
   14    Database,
   15    Star,
   16    Eraser,
   17    Inbox,
   18    CircleCheck,
   19    Lock,
   20    Search,
   21    Camera,
   22    ChevronDown,
   23    CircleHelp,
   24    Grid3x3,
   25    Images,
   26    OctagonX,
   27    Rabbit,
   28    RotateCcw,
   29    RotateCw,
   30    Route,
   31    Turtle,
   32    Hexagon,
   33    ListOrdered,
   34    Workflow,
   35    ExternalLink,
   36    Gauge,
   37    RadioTower,
   38    Satellite,
   39    ScanLine,
   40    Thermometer,
   41    ArrowRight,
   42    BicepsFlexed,
   43    Bot,
   44    BrainCircuit,
   45    Cog,
   46    Cpu,
   47    FileText,
   48    Footprints,
   49    Gamepad2,
   50    Grab,
   51    Grip,
   52    Hand,
   53    House,
   54    Info,
   55    Maximize2,
   56    Keyboard,
   57    Layers,
   58    MapPin,
   59    Mic,
   60    Navigation,
   61    OctagonAlert,
   62    PanelLeftClose,
   63    PanelLeftOpen,
   64    PersonStanding,
   65    Play,
   66    Radar,
   67    RefreshCw,
   68    ScanEye,
   69    ScanFace,
   70    Server,
   71    Settings,
   72    Shield,
   73    Square,
   74    SlidersHorizontal,
   75    Table2,
   76    Timer,
   77    TriangleAlert,
   78    Video,
   79    VideoOff,
   80    Wifi,
   81    WifiOff,
   82    Wrench,
   83    Zap,
   84    type LucideIcon,
   85  } from "lucide-react";
   86  
   87  const ICONS = {
   88    // navigation
   89    overview: House,
   90    teleop: Gamepad2,
   91    motions: PersonStanding,
   92    sensors: Radar,
   93    safety: Shield,
   94    perception: ScanEye,
   95    navigation: Navigation,
   96    manipulation: Wrench,
   97    ai: BrainCircuit,
   98    replay: Play,
   99    logs: FileText,
  100    settings: Settings,
  101    // subsystems
  102    robot: Bot,
  103    ros: Grip,
  104    backend: Server,
  105    network: Wifi,
  106    wifi_off: WifiOff,
  107    camera: Video,
  108    sdk: Cpu,
  109    state: Layers,
  110    mode: SlidersHorizontal,
  111    execution: Zap,
  112    uptime: Timer,
  113    telemetry: Activity,
  114    // capabilities
  115    locomotion: Footprints,
  116    posture: PersonStanding,
  117    builtin_action: Cog,
  118    head: ScanFace,
  119    arms: BicepsFlexed,
  120    gripper: Grab,
  121    dexterous_hand: Hand,
  122    map_pin: MapPin,
  123    voice: Mic,
  124    // ui
  125    warning: TriangleAlert,
  126    error: OctagonAlert,
  127    collapse: PanelLeftClose,
  128    expand: PanelLeftOpen,
  129    arrow_right: ArrowRight,
  130    table: Table2,
  131    keyboard: Keyboard,
  132    camera_off: VideoOff,
  133    info: Info,
  134    refresh: RefreshCw,
  135    stop_square: Square,
  136    maximize: Maximize2,
  137    external: ExternalLink,
  138    battery: BatteryMedium,
  139    lidar: ScanLine,
  140    thermometer: Thermometer,
  141    force: Gauge,
  142    gps: Satellite,
  143    uwb: RadioTower,
  144    detection: Box,
  145    face: ScanFace,
  146    pose: PersonStanding,
  147    obstacle: Hexagon,
  148    list: ListOrdered,
  149    pipeline: Workflow,
  150    snapshot: Camera,
  151    chevron_down: ChevronDown,
  152    help: CircleHelp,
  153    grid: Grid3x3,
  154    cameras: Images,
  155    stop_robot: OctagonX,
  156    fast: Rabbit,
  157    slow: Turtle,
  158    rotate_left: RotateCcw,
  159    rotate_right: RotateCw,
  160    teleop_path: Route,
  161    speed: Gauge,
  162    check: CircleCheck,
  163    lock: Lock,
  164    search: Search,
  165    inbox: Inbox,
  166    arrow_up: ArrowUp,
  167    arrow_down: ArrowDown,
  168    arrow_left: ArrowLeft,
  169    arrow_up_left: ArrowUpLeft,
  170    arrow_up_right: ArrowUpRight,
  171    star: Star,
  172    database: Database,
  173    eraser: Eraser,
  174  } satisfies Record<string, LucideIcon>;
  175  
  176  export type IconName = keyof typeof ICONS;
  177  
  178  export function Icon({ name, size = 18, strokeWidth = 1.8 }: { name: IconName; size?: number; strokeWidth?: number }) {
  179    const Glyph = ICONS[name];
  180    return <Glyph size={size} strokeWidth={strokeWidth} aria-hidden />;
  181  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Icon registry. Components refer to icons by semantic name so the icon set | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * can be swapped in one place. Glyphs come from lucide-react (ISC licence). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | import { | Statement / continuation | Contributes import { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | Activity, | Statement / continuation | Contributes Activity, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | BatteryMedium, | Statement / continuation | Contributes BatteryMedium, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | ArrowDown, | Statement / continuation | Contributes ArrowDown, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | ArrowLeft, | Statement / continuation | Contributes ArrowLeft, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | ArrowUp, | Statement / continuation | Contributes ArrowUp, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | ArrowUpLeft, | Statement / continuation | Contributes ArrowUpLeft, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | ArrowUpRight, | Statement / continuation | Contributes ArrowUpRight, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | Box, | Statement / continuation | Contributes Box, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | Database, | Statement / continuation | Contributes Database, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | Star, | Statement / continuation | Contributes Star, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | Eraser, | Statement / continuation | Contributes Eraser, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | Inbox, | Statement / continuation | Contributes Inbox, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | CircleCheck, | Statement / continuation | Contributes CircleCheck, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | Lock, | Statement / continuation | Contributes Lock, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | Search, | Statement / continuation | Contributes Search, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | Camera, | Statement / continuation | Contributes Camera, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | ChevronDown, | Statement / continuation | Contributes ChevronDown, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | CircleHelp, | Statement / continuation | Contributes CircleHelp, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | Grid3x3, | Statement / continuation | Contributes Grid3x3, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | Images, | Statement / continuation | Contributes Images, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | OctagonX, | Statement / continuation | Contributes OctagonX, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | Rabbit, | Statement / continuation | Contributes Rabbit, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | RotateCcw, | Statement / continuation | Contributes RotateCcw, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | RotateCw, | Statement / continuation | Contributes RotateCw, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | Route, | Statement / continuation | Contributes Route, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | Turtle, | Statement / continuation | Contributes Turtle, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | Hexagon, | Statement / continuation | Contributes Hexagon, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | ListOrdered, | Statement / continuation | Contributes ListOrdered, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | Workflow, | Statement / continuation | Contributes Workflow, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | ExternalLink, | Statement / continuation | Contributes ExternalLink, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | Gauge, | Statement / continuation | Contributes Gauge, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | RadioTower, | Statement / continuation | Contributes RadioTower, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | Satellite, | Statement / continuation | Contributes Satellite, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | ScanLine, | Statement / continuation | Contributes ScanLine, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | Thermometer, | Statement / continuation | Contributes Thermometer, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | ArrowRight, | Statement / continuation | Contributes ArrowRight, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | BicepsFlexed, | Statement / continuation | Contributes BicepsFlexed, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | Bot, | Statement / continuation | Contributes Bot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | BrainCircuit, | Statement / continuation | Contributes BrainCircuit, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | Cog, | Statement / continuation | Contributes Cog, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | Cpu, | Statement / continuation | Contributes Cpu, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | FileText, | Statement / continuation | Contributes FileText, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | Footprints, | Statement / continuation | Contributes Footprints, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | Gamepad2, | Statement / continuation | Contributes Gamepad2, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | Grab, | Statement / continuation | Contributes Grab, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | Grip, | Statement / continuation | Contributes Grip, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | Hand, | Statement / continuation | Contributes Hand, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | House, | Statement / continuation | Contributes House, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | Info, | Statement / continuation | Contributes Info, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | Maximize2, | Statement / continuation | Contributes Maximize2, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | Keyboard, | Statement / continuation | Contributes Keyboard, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | Layers, | Statement / continuation | Contributes Layers, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | MapPin, | Statement / continuation | Contributes MapPin, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | Mic, | Statement / continuation | Contributes Mic, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | Navigation, | Statement / continuation | Contributes Navigation, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | OctagonAlert, | Statement / continuation | Contributes OctagonAlert, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | PanelLeftClose, | Statement / continuation | Contributes PanelLeftClose, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | PanelLeftOpen, | Statement / continuation | Contributes PanelLeftOpen, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | PersonStanding, | Statement / continuation | Contributes PersonStanding, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | Play, | Statement / continuation | Contributes Play, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | Radar, | Statement / continuation | Contributes Radar, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | RefreshCw, | Statement / continuation | Contributes RefreshCw, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | ScanEye, | Statement / continuation | Contributes ScanEye, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | ScanFace, | Statement / continuation | Contributes ScanFace, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | Server, | Statement / continuation | Contributes Server, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | Settings, | Statement / continuation | Contributes Settings, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | Shield, | Statement / continuation | Contributes Shield, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | Square, | Statement / continuation | Contributes Square, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | SlidersHorizontal, | Statement / continuation | Contributes SlidersHorizontal, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | Table2, | Statement / continuation | Contributes Table2, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | Timer, | Statement / continuation | Contributes Timer, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | TriangleAlert, | Statement / continuation | Contributes TriangleAlert, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | Video, | Statement / continuation | Contributes Video, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | VideoOff, | Statement / continuation | Contributes VideoOff, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | Wifi, | Statement / continuation | Contributes Wifi, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | WifiOff, | Statement / continuation | Contributes WifiOff, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | Wrench, | Statement / continuation | Contributes Wrench, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | Zap, | Statement / continuation | Contributes Zap, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | type LucideIcon, | Type, namespace or function declaration | Introduces type LucideIcon,. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 85 | } from "lucide-react"; | Statement / continuation | Contributes } from "lucide-react"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | const ICONS = { | Assignment / declaration | Sets or initializes state with const ICONS = {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 88 | // navigation | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 89 | overview: House, | Statement / continuation | Contributes overview: House, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | teleop: Gamepad2, | Statement / continuation | Contributes teleop: Gamepad2, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | motions: PersonStanding, | Statement / continuation | Contributes motions: PersonStanding, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | sensors: Radar, | Statement / continuation | Contributes sensors: Radar, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | safety: Shield, | Statement / continuation | Contributes safety: Shield, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | perception: ScanEye, | Statement / continuation | Contributes perception: ScanEye, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | navigation: Navigation, | Statement / continuation | Contributes navigation: Navigation, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | manipulation: Wrench, | Statement / continuation | Contributes manipulation: Wrench, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | ai: BrainCircuit, | Statement / continuation | Contributes ai: BrainCircuit, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | replay: Play, | Statement / continuation | Contributes replay: Play, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | logs: FileText, | Statement / continuation | Contributes logs: FileText, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | settings: Settings, | Statement / continuation | Contributes settings: Settings, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | // subsystems | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 102 | robot: Bot, | Statement / continuation | Contributes robot: Bot, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | ros: Grip, | Statement / continuation | Contributes ros: Grip, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | backend: Server, | Statement / continuation | Contributes backend: Server, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | network: Wifi, | Statement / continuation | Contributes network: Wifi, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | wifi_off: WifiOff, | Statement / continuation | Contributes wifi_off: WifiOff, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | camera: Video, | Statement / continuation | Contributes camera: Video, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | sdk: Cpu, | Statement / continuation | Contributes sdk: Cpu, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | state: Layers, | Statement / continuation | Contributes state: Layers, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | mode: SlidersHorizontal, | Statement / continuation | Contributes mode: SlidersHorizontal, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | execution: Zap, | Statement / continuation | Contributes execution: Zap, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | uptime: Timer, | Statement / continuation | Contributes uptime: Timer, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | telemetry: Activity, | Statement / continuation | Contributes telemetry: Activity, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | // capabilities | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 115 | locomotion: Footprints, | Statement / continuation | Contributes locomotion: Footprints, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | posture: PersonStanding, | Statement / continuation | Contributes posture: PersonStanding, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | builtin_action: Cog, | Statement / continuation | Contributes builtin_action: Cog, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | head: ScanFace, | Statement / continuation | Contributes head: ScanFace, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | arms: BicepsFlexed, | Statement / continuation | Contributes arms: BicepsFlexed, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | gripper: Grab, | Statement / continuation | Contributes gripper: Grab, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | dexterous_hand: Hand, | Statement / continuation | Contributes dexterous_hand: Hand, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | map_pin: MapPin, | Statement / continuation | Contributes map_pin: MapPin, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | voice: Mic, | Statement / continuation | Contributes voice: Mic, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | // ui | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 125 | warning: TriangleAlert, | Statement / continuation | Contributes warning: TriangleAlert, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | error: OctagonAlert, | Statement / continuation | Contributes error: OctagonAlert, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | collapse: PanelLeftClose, | Statement / continuation | Contributes collapse: PanelLeftClose, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | expand: PanelLeftOpen, | Statement / continuation | Contributes expand: PanelLeftOpen, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | arrow_right: ArrowRight, | Statement / continuation | Contributes arrow_right: ArrowRight, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | table: Table2, | Statement / continuation | Contributes table: Table2, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | keyboard: Keyboard, | Statement / continuation | Contributes keyboard: Keyboard, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | camera_off: VideoOff, | Statement / continuation | Contributes camera_off: VideoOff, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | info: Info, | Statement / continuation | Contributes info: Info, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | refresh: RefreshCw, | Statement / continuation | Contributes refresh: RefreshCw, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | stop_square: Square, | Statement / continuation | Contributes stop_square: Square, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 | maximize: Maximize2, | Statement / continuation | Contributes maximize: Maximize2, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | external: ExternalLink, | Statement / continuation | Contributes external: ExternalLink, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | battery: BatteryMedium, | Statement / continuation | Contributes battery: BatteryMedium, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | lidar: ScanLine, | Statement / continuation | Contributes lidar: ScanLine, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 | thermometer: Thermometer, | Statement / continuation | Contributes thermometer: Thermometer, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | force: Gauge, | Statement / continuation | Contributes force: Gauge, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | gps: Satellite, | Statement / continuation | Contributes gps: Satellite, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | uwb: RadioTower, | Statement / continuation | Contributes uwb: RadioTower, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | detection: Box, | Statement / continuation | Contributes detection: Box, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | face: ScanFace, | Statement / continuation | Contributes face: ScanFace, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 146 | pose: PersonStanding, | Statement / continuation | Contributes pose: PersonStanding, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | obstacle: Hexagon, | Statement / continuation | Contributes obstacle: Hexagon, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 | list: ListOrdered, | Statement / continuation | Contributes list: ListOrdered, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 | pipeline: Workflow, | Statement / continuation | Contributes pipeline: Workflow, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | snapshot: Camera, | Statement / continuation | Contributes snapshot: Camera, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 | chevron_down: ChevronDown, | Statement / continuation | Contributes chevron_down: ChevronDown, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 152 | help: CircleHelp, | Statement / continuation | Contributes help: CircleHelp, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | grid: Grid3x3, | Statement / continuation | Contributes grid: Grid3x3, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 | cameras: Images, | Statement / continuation | Contributes cameras: Images, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | stop_robot: OctagonX, | Statement / continuation | Contributes stop_robot: OctagonX, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | fast: Rabbit, | Statement / continuation | Contributes fast: Rabbit, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 | slow: Turtle, | Statement / continuation | Contributes slow: Turtle, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 158 | rotate_left: RotateCcw, | Statement / continuation | Contributes rotate_left: RotateCcw, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 | rotate_right: RotateCw, | Statement / continuation | Contributes rotate_right: RotateCw, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | teleop_path: Route, | Statement / continuation | Contributes teleop_path: Route, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 161 | speed: Gauge, | Statement / continuation | Contributes speed: Gauge, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 | check: CircleCheck, | Statement / continuation | Contributes check: CircleCheck, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 163 | lock: Lock, | Statement / continuation | Contributes lock: Lock, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | search: Search, | Statement / continuation | Contributes search: Search, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | inbox: Inbox, | Statement / continuation | Contributes inbox: Inbox, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 | arrow_up: ArrowUp, | Statement / continuation | Contributes arrow_up: ArrowUp, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | arrow_down: ArrowDown, | Statement / continuation | Contributes arrow_down: ArrowDown, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | arrow_left: ArrowLeft, | Statement / continuation | Contributes arrow_left: ArrowLeft, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | arrow_up_left: ArrowUpLeft, | Statement / continuation | Contributes arrow_up_left: ArrowUpLeft, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | arrow_up_right: ArrowUpRight, | Statement / continuation | Contributes arrow_up_right: ArrowUpRight, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | star: Star, | Statement / continuation | Contributes star: Star, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 | database: Database, | Statement / continuation | Contributes database: Database, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 173 | eraser: Eraser, | Statement / continuation | Contributes eraser: Eraser, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 174 | } satisfies Record&lt;string, LucideIcon&gt;; | Statement / continuation | Contributes } satisfies Record&lt;string, LucideIcon&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 | export type IconName = keyof typeof ICONS; | Assignment / declaration | Sets or initializes state with export type IconName = keyof typeof ICONS;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | export function Icon({ name, size = 18, strokeWidth = 1.8 }: { name: IconName; size?: number; strokeWidth?: number }) { | Type, namespace or function declaration | Introduces export function Icon({ name, size = 18, strokeWidth = 1.8 }: { name: IconName; size?: number; strokeWidth?: number }) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 179 | const Glyph = ICONS[name]; | Assignment / declaration | Sets or initializes state with const Glyph = ICONS[name];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 180 | return &lt;Glyph size={size} strokeWidth={strokeWidth} aria-hidden /&gt;; | Control transfer | Executes return &lt;Glyph size={size} strokeWidth={strokeWidth} aria-hidden /&gt;; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 181 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-e89a14b6183e8e"></a>

#### 10.459 Booster_T2/dashboard/frontend/src/components/MetricCard.tsx

- Package and format — · tsx · browser / Node.js build. 42 lines.
- Role MetricCard — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import { formatNumber } from "@/utils/format";
    2  
    3  interface MetricCardProps {
    4    label: string;
    5    value: number | null | undefined;
    6    unit: string;
    7    /** Symmetric limit: draws a scale from -limit to +limit with a marker. */
    8    limit: number;
    9    /** CSS colour for the value and marker (series colour). */
   10    color: string;
   11    digits?: number;
   12    stale?: boolean;
   13  }
   14  
   15  /** Large numeric readout with a ±limit scale and position marker. */
   16  export function MetricCard({ label, value, unit, limit, color, digits = 2, stale }: MetricCardProps) {
   17    const has = value !== null && value !== undefined && Number.isFinite(value);
   18    const ratio = has ? Math.max(-1, Math.min(1, value / limit)) : 0;
   19    const ticks = Array.from({ length: 11 }, (_, i) => i);
   20    return (
   21      <div className={`metric ${stale ? "metric--stale" : ""}`} style={{ ["--metric-color" as string]: color }}>
   22        <span className="metric__label">
   23          {label} <span className="metric__unit">({unit})</span>
   24        </span>
   25        <div className="metric__row">
   26          <span className="metric__value mono">{has ? formatNumber(value, digits).replace(/^\+/, "") : "—"}</span>
   27          <div className="metric__scale" aria-hidden>
   28            <div className="metric__track">
   29              {ticks.map((i) => (
   30                <span key={i} className={`metric__tick ${i === 5 ? "metric__tick--zero" : ""}`} style={{ left: `${i * 10}%` }} />
   31              ))}
   32              {has && <span className="metric__marker" style={{ left: `${50 + ratio * 50}%` }} />}
   33            </div>
   34            <div className="metric__ends mono">
   35              <span>-{limit.toFixed(2)}</span>
   36              <span>{limit.toFixed(2)}</span>
   37            </div>
   38          </div>
   39        </div>
   40      </div>
   41    );
   42  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import { formatNumber } from "@/utils/format"; | Statement / continuation | Contributes import { formatNumber } from "@/utils/format"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | interface MetricCardProps { | Type, namespace or function declaration | Introduces interface MetricCardProps {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | value: number \| null \| undefined; | Statement / continuation | Contributes value: number \| null \| undefined; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | unit: string; | Statement / continuation | Contributes unit: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | /** Symmetric limit: draws a scale from -limit to +limit with a marker. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 8 | limit: number; | Statement / continuation | Contributes limit: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | /** CSS colour for the value and marker (series colour). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 | color: string; | Statement / continuation | Contributes color: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | digits?: number; | Statement / continuation | Contributes digits?: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | stale?: boolean; | Statement / continuation | Contributes stale?: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | /** Large numeric readout with a ±limit scale and position marker. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 16 | export function MetricCard({ label, value, unit, limit, color, digits = 2, stale }: MetricCardProps) { | Type, namespace or function declaration | Introduces export function MetricCard({ label, value, unit, limit, color, digits = 2, stale }: MetricCardProps) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 17 | const has = value !== null && value !== undefined && Number.isFinite(value); | Assignment / declaration | Sets or initializes state with const has = value !== null && value !== undefined && Number.isFinite(value);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | const ratio = has ? Math.max(-1, Math.min(1, value / limit)) : 0; | Assignment / declaration | Sets or initializes state with const ratio = has ? Math.max(-1, Math.min(1, value / limit)) : 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | const ticks = Array.from({ length: 11 }, (_, i) =&gt; i); | Assignment / declaration | Sets or initializes state with const ticks = Array.from({ length: 11 }, (_, i) =&gt; i);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 20 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 21 | &lt;div className={`metric ${stale ? "metric--stale" : ""}`} style={{ ["--metric-color" as string]: color }}&gt; | Assignment / declaration | Sets or initializes state with &lt;div className={`metric ${stale ? "metric--stale" : ""}`} style={{ ["--metric-color" as string]: color }}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | &lt;span className="metric__label"&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="metric__label"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | {label} &lt;span className="metric__unit"&gt;({unit})&lt;/span&gt; | Assignment / declaration | Sets or initializes state with {label} &lt;span className="metric__unit"&gt;({unit})&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 25 | &lt;div className="metric__row"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="metric__row"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | &lt;span className="metric__value mono"&gt;{has ? formatNumber(value, digits).replace(/^\\+/, "") : "—"}&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="metric__value mono"&gt;{has ? formatNumber(value, digits).replace(/^\\+/, "") : "—"}&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 | &lt;div className="metric__scale" aria-hidden&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="metric__scale" aria-hidden&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 | &lt;div className="metric__track"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="metric__track"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 | {ticks.map((i) =&gt; ( | Call, signature or argument list | Uses ticks.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ticks.map |
| 30 | &lt;span key={i} className={`metric__tick ${i === 5 ? "metric__tick--zero" : ""}`} style={{ left: `${i * 10}%` }} /&gt; | Assignment / declaration | Sets or initializes state with &lt;span key={i} className={`metric__tick ${i === 5 ? "metric__tick--zero" : ""}`} style={{ left: `${i * 10}%` }} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | {has && &lt;span className="metric__marker" style={{ left: `${50 + ratio * 50}%` }} /&gt;} | Assignment / declaration | Sets or initializes state with {has && &lt;span className="metric__marker" style={{ left: `${50 + ratio * 50}%` }} /&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 34 | &lt;div className="metric__ends mono"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="metric__ends mono"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | &lt;span&gt;-{limit.toFixed(2)}&lt;/span&gt; | Call, signature or argument list | Uses limit.toFixed in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | limit.toFixed |
| 36 | &lt;span&gt;{limit.toFixed(2)}&lt;/span&gt; | Call, signature or argument list | Uses limit.toFixed in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | limit.toFixed |
| 37 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 38 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 39 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 40 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 41 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-a8b6288ec45a54"></a>

#### 10.460 Booster_T2/dashboard/frontend/src/components/PageHeader.test.tsx

- Package and format — · tsx · browser / Node.js build. 23 lines.
- Role PageHeader.test — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import { renderToStaticMarkup } from "react-dom/server";
    2  import { describe, expect, it } from "vitest";
    3  import { PageHeader } from "./PageHeader";
    4  
    5  describe("PageHeader", () => {
    6    it("renders title, badges, subtitle and actions in the shared title area", () => {
    7      const html = renderToStaticMarkup(
    8        <PageHeader title="Sensors" subtitle="Read-only" badges={<span>MOCK</span>} actions={<button>Go</button>} actionsClassName="sensors__tools" />,
    9      );
   10      expect(html).toMatch(/^<header class="page-header">/);
   11      expect(html).toContain('<h1 class="page-header__title">Sensors</h1><div class="page-header__badges"><span>MOCK</span></div>');
   12      expect(html).toContain('<p class="page-header__subtitle">Read-only</p>');
   13      expect(html).toContain('<div class="page-header__actions sensors__tools"><button>Go</button></div>');
   14    });
   15  
   16    it("omits empty slots and supports the stacked variant", () => {
   17      const html = renderToStaticMarkup(<PageHeader title="Teleop" stacked className="teleop__header" />);
   18      expect(html).toContain('class="page-header page-header--stacked teleop__header"');
   19      expect(html).not.toContain("page-header__badges");
   20      expect(html).not.toContain("page-header__subtitle");
   21      expect(html).not.toContain("page-header__actions");
   22    });
   23  });
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import { renderToStaticMarkup } from "react-dom/server"; | Statement / continuation | Contributes import { renderToStaticMarkup } from "react-dom/server"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import { describe, expect, it } from "vitest"; | Statement / continuation | Contributes import { describe, expect, it } from "vitest"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | import { PageHeader } from "./PageHeader"; | Statement / continuation | Contributes import { PageHeader } from "./PageHeader"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | describe("PageHeader", () =&gt; { | Call, signature or argument list | Uses describe in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | describe |
| 6 | it("renders title, badges, subtitle and actions in the shared title area", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 7 | const html = renderToStaticMarkup( | Assignment / declaration | Sets or initializes state with const html = renderToStaticMarkup(. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 8 | &lt;PageHeader title="Sensors" subtitle="Read-only" badges={&lt;span&gt;MOCK&lt;/span&gt;} actions={&lt;button&gt;Go&lt;/button&gt;} actionsClassName="sensors__tools" /&gt;, | Assignment / declaration | Sets or initializes state with &lt;PageHeader title="Sensors" subtitle="Read-only" badges={&lt;span&gt;MOCK&lt;/span&gt;} actions={&lt;button&gt;Go&lt;/button&gt;} actionsClassName="sensors__tools" /&gt;,. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 9 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | expect(html).toMatch(/^&lt;header class="page-header"&gt;/); | Assignment / declaration | Sets or initializes state with expect(html).toMatch(/^&lt;header class="page-header"&gt;/);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | expect(html).toContain('&lt;h1 class="page-header__title"&gt;Sensors&lt;/h1&gt;&lt;div class="page-header__badges"&gt;&lt;span&gt;MOCK&lt;/span&gt;&lt;/div&gt;'); | Assignment / declaration | Sets or initializes state with expect(html).toContain('&lt;h1 class="page-header__title"&gt;Sensors&lt;/h1&gt;&lt;div class="page-header__badges"&gt;&lt;span&gt;MOCK&lt;/span&gt;&lt;/div&gt;');. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 | expect(html).toContain('&lt;p class="page-header__subtitle"&gt;Read-only&lt;/p&gt;'); | Assignment / declaration | Sets or initializes state with expect(html).toContain('&lt;p class="page-header__subtitle"&gt;Read-only&lt;/p&gt;');. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 | expect(html).toContain('&lt;div class="page-header__actions sensors__tools"&gt;&lt;button&gt;Go&lt;/button&gt;&lt;/div&gt;'); | Assignment / declaration | Sets or initializes state with expect(html).toContain('&lt;div class="page-header__actions sensors__tools"&gt;&lt;button&gt;Go&lt;/button&gt;&lt;/div&gt;');. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | it("omits empty slots and supports the stacked variant", () =&gt; { | Call, signature or argument list | Uses it in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | it |
| 17 | const html = renderToStaticMarkup(&lt;PageHeader title="Teleop" stacked className="teleop__header" /&gt;); | Assignment / declaration | Sets or initializes state with const html = renderToStaticMarkup(&lt;PageHeader title="Teleop" stacked className="teleop__header" /&gt;);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | expect(html).toContain('class="page-header page-header--stacked teleop__header"'); | Assignment / declaration | Sets or initializes state with expect(html).toContain('class="page-header page-header--stacked teleop__header"');. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | expect(html).not.toContain("page-header__badges"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 20 | expect(html).not.toContain("page-header__subtitle"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 21 | expect(html).not.toContain("page-header__actions"); | Call, signature or argument list | Uses expect in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | expect |
| 22 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-4890ba1d43eb1a"></a>

#### 10.461 Booster_T2/dashboard/frontend/src/components/PageHeader.tsx

- Package and format — · tsx · browser / Node.js build. 38 lines.
- Role PageHeader — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import type { ReactNode } from "react";
    2  
    3  interface PageHeaderProps {
    4    title: string;
    5    /** Optional glyph before the title. */
    6    icon?: ReactNode;
    7    subtitle?: ReactNode;
    8    /** Badges beside the title (mode, MOCK, dry run...). */
    9    badges?: ReactNode;
   10    /** Page tools and actions, right-aligned; wraps below the title on narrow screens. */
   11    actions?: ReactNode;
   12    /** Subtitle under the title row instead of beside it (long subtitles). */
   13    stacked?: boolean;
   14    /** Page hook for page-specific header rules, e.g. "teleop__header". */
   15    className?: string;
   16    /** Page hook for page-specific tool rules, e.g. "sensors__tools". */
   17    actionsClassName?: string;
   18  }
   19  
   20  /** The page title area: every page starts with this (Stage 03). */
   21  export function PageHeader({ title, icon, subtitle, badges, actions, stacked, className, actionsClassName }: PageHeaderProps) {
   22    const classes = ["page-header", stacked && "page-header--stacked", className].filter(Boolean).join(" ");
   23    return (
   24      <header className={classes}>
   25        <div className="page-header__heading">
   26          <div className="page-header__title-row">
   27            <h1 className={icon ? "page-header__title page-header__title--icon" : "page-header__title"}>
   28              {icon}
   29              {title}
   30            </h1>
   31            {badges && <div className="page-header__badges">{badges}</div>}
   32          </div>
   33          {subtitle && <p className="page-header__subtitle">{subtitle}</p>}
   34        </div>
   35        {actions && <div className={["page-header__actions", actionsClassName].filter(Boolean).join(" ")}>{actions}</div>}
   36      </header>
   37    );
   38  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import type { ReactNode } from "react"; | Statement / continuation | Contributes import type { ReactNode } from "react"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | interface PageHeaderProps { | Type, namespace or function declaration | Introduces interface PageHeaderProps {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 | title: string; | Statement / continuation | Contributes title: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | /** Optional glyph before the title. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | icon?: ReactNode; | Statement / continuation | Contributes icon?: ReactNode; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | subtitle?: ReactNode; | Statement / continuation | Contributes subtitle?: ReactNode; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | /** Badges beside the title (mode, MOCK, dry run...). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 | badges?: ReactNode; | Statement / continuation | Contributes badges?: ReactNode; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | /** Page tools and actions, right-aligned; wraps below the title on narrow screens. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | actions?: ReactNode; | Statement / continuation | Contributes actions?: ReactNode; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | /** Subtitle under the title row instead of beside it (long subtitles). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | stacked?: boolean; | Statement / continuation | Contributes stacked?: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | /** Page hook for page-specific header rules, e.g. "teleop__header". */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 15 | className?: string; | Statement / continuation | Contributes className?: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | /** Page hook for page-specific tool rules, e.g. "sensors__tools". */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 17 | actionsClassName?: string; | Statement / continuation | Contributes actionsClassName?: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | /** The page title area: every page starts with this (Stage 03). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 21 | export function PageHeader({ title, icon, subtitle, badges, actions, stacked, className, actionsClassName }: PageHeaderProps) { | Type, namespace or function declaration | Introduces export function PageHeader({ title, icon, subtitle, badges, actions, stacked, className, actionsClassName }: PageHeaderProps) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 22 | const classes = ["page-header", stacked && "page-header--stacked", className].filter(Boolean).join(" "); | Assignment / declaration | Sets or initializes state with const classes = ["page-header", stacked && "page-header--stacked", className].filter(Boolean).join(" ");. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 24 | &lt;header className={classes}&gt; | Assignment / declaration | Sets or initializes state with &lt;header className={classes}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 | &lt;div className="page-header__heading"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="page-header__heading"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | &lt;div className="page-header__title-row"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="page-header__title-row"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 | &lt;h1 className={icon ? "page-header__title page-header__title--icon" : "page-header__title"}&gt; | Assignment / declaration | Sets or initializes state with &lt;h1 className={icon ? "page-header__title page-header__title--icon" : "page-header__title"}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 | {icon} | Statement / continuation | Contributes {icon} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | {title} | Statement / continuation | Contributes {title} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | &lt;/h1&gt; | JSX or markup | Contributes &lt;/h1&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 31 | {badges && &lt;div className="page-header__badges"&gt;{badges}&lt;/div&gt;} | Assignment / declaration | Sets or initializes state with {badges && &lt;div className="page-header__badges"&gt;{badges}&lt;/div&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 33 | {subtitle && &lt;p className="page-header__subtitle"&gt;{subtitle}&lt;/p&gt;} | Assignment / declaration | Sets or initializes state with {subtitle && &lt;p className="page-header__subtitle"&gt;{subtitle}&lt;/p&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 | {actions && &lt;div className={["page-header__actions", actionsClassName].filter(Boolean).join(" ")}&gt;{actions}&lt;/div&gt;} | Assignment / declaration | Sets or initializes state with {actions && &lt;div className={["page-header__actions", actionsClassName].filter(Boolean).join(" ")}&gt;{actions}&lt;/div&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | &lt;/header&gt; | JSX or markup | Contributes &lt;/header&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 37 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-0b600fd29713aa"></a>

#### 10.462 Booster_T2/dashboard/frontend/src/components/Panel.tsx

- Package and format — · tsx · browser / Node.js build. 49 lines.
- Role Panel — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import type { ReactNode } from "react";
    2  import { Link } from "react-router-dom";
    3  import { ErrorBoundary } from "./ErrorBoundary";
    4  import { Icon, type IconName } from "./Icon";
    5  
    6  interface PanelProps {
    7    title: string;
    8    /** Optional glyph before the title. */
    9    icon?: IconName;
   10    /** Right side of the header (badges, age indicators...). */
   11    meta?: ReactNode;
   12    /** Optional "View all →" style link in the header. */
   13    link?: { to: string; label: string };
   14    /** When set, content is dimmed and a banner explains why it is not live. */
   15    frozen?: string | null;
   16    className?: string;
   17    bodyClassName?: string;
   18    children: ReactNode;
   19  }
   20  
   21  /** Card with a header. Each panel isolates its own render errors. */
   22  export function Panel({ title, icon, meta, link, frozen, className = "", bodyClassName = "", children }: PanelProps) {
   23    return (
   24      <section className={`panel ${frozen ? "panel--frozen" : ""} ${className}`} aria-label={title}>
   25        <header className="panel__header">
   26          <h2 className="panel__title">
   27            {icon && <Icon name={icon} size={17} />}
   28            {title}
   29          </h2>
   30          <div className="panel__meta">
   31            {meta}
   32            {link && (
   33              <Link className="panel__link" to={link.to}>
   34                {link.label} <Icon name="arrow_right" size={14} />
   35              </Link>
   36            )}
   37          </div>
   38        </header>
   39        {frozen && (
   40          <div className="panel__frozen" role="status">
   41            {frozen}
   42          </div>
   43        )}
   44        <div className={`panel__body ${bodyClassName}`}>
   45          <ErrorBoundary scope={title}>{children}</ErrorBoundary>
   46        </div>
   47      </section>
   48    );
   49  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import type { ReactNode } from "react"; | Statement / continuation | Contributes import type { ReactNode } from "react"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import { Link } from "react-router-dom"; | Statement / continuation | Contributes import { Link } from "react-router-dom"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | import { ErrorBoundary } from "./ErrorBoundary"; | Statement / continuation | Contributes import { ErrorBoundary } from "./ErrorBoundary"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | import { Icon, type IconName } from "./Icon"; | Statement / continuation | Contributes import { Icon, type IconName } from "./Icon"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | interface PanelProps { | Type, namespace or function declaration | Introduces interface PanelProps {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 7 | title: string; | Statement / continuation | Contributes title: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | /** Optional glyph before the title. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 9 | icon?: IconName; | Statement / continuation | Contributes icon?: IconName; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | /** Right side of the header (badges, age indicators...). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | meta?: ReactNode; | Statement / continuation | Contributes meta?: ReactNode; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | /** Optional "View all →" style link in the header. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | link?: { to: string; label: string }; | Statement / continuation | Contributes link?: { to: string; label: string }; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | /** When set, content is dimmed and a banner explains why it is not live. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 15 | frozen?: string \| null; | Statement / continuation | Contributes frozen?: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | className?: string; | Statement / continuation | Contributes className?: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | bodyClassName?: string; | Statement / continuation | Contributes bodyClassName?: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | children: ReactNode; | Statement / continuation | Contributes children: ReactNode; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | /** Card with a header. Each panel isolates its own render errors. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 22 | export function Panel({ title, icon, meta, link, frozen, className = "", bodyClassName = "", children }: PanelProps) { | Type, namespace or function declaration | Introduces export function Panel({ title, icon, meta, link, frozen, className = "", bodyClassName = "", children }: PanelProps) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 23 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 24 | &lt;section className={`panel ${frozen ? "panel--frozen" : ""} ${className}`} aria-label={title}&gt; | Assignment / declaration | Sets or initializes state with &lt;section className={`panel ${frozen ? "panel--frozen" : ""} ${className}`} aria-label={title}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 | &lt;header className="panel__header"&gt; | Assignment / declaration | Sets or initializes state with &lt;header className="panel__header"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | &lt;h2 className="panel__title"&gt; | Assignment / declaration | Sets or initializes state with &lt;h2 className="panel__title"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 | {icon && &lt;Icon name={icon} size={17} /&gt;} | Assignment / declaration | Sets or initializes state with {icon && &lt;Icon name={icon} size={17} /&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 | {title} | Statement / continuation | Contributes {title} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | &lt;/h2&gt; | JSX or markup | Contributes &lt;/h2&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 30 | &lt;div className="panel__meta"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="panel__meta"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | {meta} | Statement / continuation | Contributes {meta} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | {link && ( | Statement / continuation | Contributes {link && ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | &lt;Link className="panel__link" to={link.to}&gt; | Assignment / declaration | Sets or initializes state with &lt;Link className="panel__link" to={link.to}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | {link.label} &lt;Icon name="arrow_right" size={14} /&gt; | Assignment / declaration | Sets or initializes state with {link.label} &lt;Icon name="arrow_right" size={14} /&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | &lt;/Link&gt; | JSX or markup | Contributes &lt;/Link&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 36 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 38 | &lt;/header&gt; | JSX or markup | Contributes &lt;/header&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 39 | {frozen && ( | Statement / continuation | Contributes {frozen && ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | &lt;div className="panel__frozen" role="status"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="panel__frozen" role="status"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | {frozen} | Statement / continuation | Contributes {frozen} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 43 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | &lt;div className={`panel__body ${bodyClassName}`}&gt; | Assignment / declaration | Sets or initializes state with &lt;div className={`panel__body ${bodyClassName}`}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 | &lt;ErrorBoundary scope={title}&gt;{children}&lt;/ErrorBoundary&gt; | Assignment / declaration | Sets or initializes state with &lt;ErrorBoundary scope={title}&gt;{children}&lt;/ErrorBoundary&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 47 | &lt;/section&gt; | JSX or markup | Contributes &lt;/section&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 48 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-a91d0951fdcf71"></a>

#### 10.463 Booster_T2/dashboard/frontend/src/components/RobotSelector.tsx

- Package and format — · tsx · browser / Node.js build. 107 lines.
- Role RobotSelector — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import { StatusBadge } from "@/components/StatusBadge";
    2  import { robotHealth, useHealthStore } from "@/stores/healthStore";
    3  import { integrationLabel, selectionBlockReason, useRobotStore } from "@/stores/robotStore";
    4  import type { RobotDescriptor, RobotId } from "@/types/robots";
    5  import { titleLabel } from "@/utils/status";
    6  
    7  import "@/styles/robot-selector.css";
    8  
    9  const SCOPE_NOTE =
   10    "Changes the active robot only. Pages are not robot-aware yet: their data and commands still come from the current backend feed.";
   11  
   12  /**
   13   * Active-robot selector, mounted in the top-bar robot area (Stage 04).
   14   * Reads and changes the shared robot store; it holds no robot state itself.
   15   * Stage 11: each selectable robot's option also names its status from the
   16   * shared health store (no polling of its own). Blocked robots keep their
   17   * integration label and stay disabled.
   18   */
   19  export function RobotSelector() {
   20    const robots = useRobotStore((s) => s.robots);
   21    const active = useRobotStore((s) => s.active);
   22    const status = useRobotStore((s) => s.status);
   23    const error = useRobotStore((s) => s.error);
   24    const pending = useRobotStore((s) => s.pending);
   25    const selectError = useRobotStore((s) => s.selectError);
   26    const load = useRobotStore((s) => s.load);
   27    const select = useRobotStore((s) => s.select);
   28    const health = useHealthStore((s) => s.health);
   29  
   30    if (status === "error" || (status === "ready" && !active)) {
   31      return (
   32        <div className="robot-selector robot-selector--error" title={error ?? undefined}>
   33          <span className="robot-selector__label">Active robot</span>
   34          <span className="robot-selector__problem" role="alert">
   35            {error ?? "Active robot unknown"}
   36          </span>
   37          <button type="button" className="btn btn--sm robot-selector__retry" onClick={() => void load()}>
   38            Retry
   39          </button>
   40        </div>
   41      );
   42    }
   43  
   44    if (!active) {
   45      return (
   46        <div className="robot-selector" aria-busy="true">
   47          <span className="robot-selector__label">Active robot</span>
   48          <span className="robot-selector__loading">Loading robots…</span>
   49        </div>
   50      );
   51    }
   52  
   53    const blocked = robots.map(selectionBlockReason).filter((r): r is string => r !== null);
   54    const optionLabel = (robot: RobotDescriptor) => {
   55      if (!robot.selectable) return `${robot.name} (${integrationLabel(robot.integration_state)})`;
   56      const status = robotHealth(health, robot.id)?.status;
   57      return status ? `${robot.name} · ${titleLabel(status)}` : robot.name;
   58    };
   59    const optionTitle = (robot: RobotDescriptor) => {
   60      const blockedBy = selectionBlockReason(robot);
   61      if (blockedBy) return blockedBy;
   62      const entry = robotHealth(health, robot.id);
   63      return entry ? `${entry.name}: ${titleLabel(entry.status)}. ${entry.detail}` : undefined;
   64    };
   65    const pendingCount = robots.filter((r) => r.integration_state === "integration_pending").length;
   66  
   67    return (
   68      <div className="robot-selector" aria-busy={pending !== null}>
   69        <label className="robot-selector__label" htmlFor="active-robot-select">
   70          Active robot
   71        </label>
   72        <div className="robot-selector__row">
   73          <select
   74            id="active-robot-select"
   75            className="select select--sm robot-selector__select"
   76            value={active.id}
   77            disabled={pending !== null}
   78            title={[SCOPE_NOTE, ...blocked].join("\n")}
   79            onChange={(event) => void select(event.target.value as RobotId)}
   80          >
   81            {robots.map((robot) => (
   82              <option key={robot.id} value={robot.id} disabled={!robot.selectable} title={optionTitle(robot)}>
   83                {optionLabel(robot)}
   84              </option>
   85            ))}
   86          </select>
   87          {pendingCount > 0 && (
   88            <StatusBadge
   89              state="INTEGRATION_PENDING"
   90              size="sm"
   91              label={`${pendingCount} PENDING`}
   92              title={blocked.join("\n")}
   93            />
   94          )}
   95        </div>
   96        {selectError ? (
   97          <span className="robot-selector__error" role="alert" title={selectError}>
   98            {selectError}
   99          </span>
  100        ) : (
  101          <span className="robot-selector__meta">
  102            {pending ? "Switching…" : `${active.manufacturer} · ${active.model}`}
  103          </span>
  104        )}
  105      </div>
  106    );
  107  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import { StatusBadge } from "@/components/StatusBadge"; | Statement / continuation | Contributes import { StatusBadge } from "@/components/StatusBadge"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | import { robotHealth, useHealthStore } from "@/stores/healthStore"; | Statement / continuation | Contributes import { robotHealth, useHealthStore } from "@/stores/healthStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | import { integrationLabel, selectionBlockReason, useRobotStore } from "@/stores/robotStore"; | Statement / continuation | Contributes import { integrationLabel, selectionBlockReason, useRobotStore } from "@/stores/robotStore"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | import type { RobotDescriptor, RobotId } from "@/types/robots"; | Statement / continuation | Contributes import type { RobotDescriptor, RobotId } from "@/types/robots"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | import { titleLabel } from "@/utils/status"; | Statement / continuation | Contributes import { titleLabel } from "@/utils/status"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | import "@/styles/robot-selector.css"; | Statement / continuation | Contributes import "@/styles/robot-selector.css"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | const SCOPE_NOTE = | Statement / continuation | Contributes const SCOPE_NOTE = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | "Changes the active robot only. Pages are not robot-aware yet: their data and commands still come from the current backend feed."; | Statement / continuation | Contributes "Changes the active robot only. Pages are not robot-aware yet: their data and commands still come from the current backend feed."; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | * Active-robot selector, mounted in the top-bar robot area (Stage 04). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 | * Reads and changes the shared robot store; it holds no robot state itself. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 15 | * Stage 11: each selectable robot's option also names its status from the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 16 | * shared health store (no polling of its own). Blocked robots keep their | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 17 | * integration label and stay disabled. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 19 | export function RobotSelector() { | Type, namespace or function declaration | Introduces export function RobotSelector() {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 20 | const robots = useRobotStore((s) =&gt; s.robots); | Assignment / declaration | Sets or initializes state with const robots = useRobotStore((s) =&gt; s.robots);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 21 | const active = useRobotStore((s) =&gt; s.active); | Assignment / declaration | Sets or initializes state with const active = useRobotStore((s) =&gt; s.active);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | const status = useRobotStore((s) =&gt; s.status); | Assignment / declaration | Sets or initializes state with const status = useRobotStore((s) =&gt; s.status);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | const error = useRobotStore((s) =&gt; s.error); | Assignment / declaration | Sets or initializes state with const error = useRobotStore((s) =&gt; s.error);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 | const pending = useRobotStore((s) =&gt; s.pending); | Assignment / declaration | Sets or initializes state with const pending = useRobotStore((s) =&gt; s.pending);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 25 | const selectError = useRobotStore((s) =&gt; s.selectError); | Assignment / declaration | Sets or initializes state with const selectError = useRobotStore((s) =&gt; s.selectError);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | const load = useRobotStore((s) =&gt; s.load); | Assignment / declaration | Sets or initializes state with const load = useRobotStore((s) =&gt; s.load);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 | const select = useRobotStore((s) =&gt; s.select); | Assignment / declaration | Sets or initializes state with const select = useRobotStore((s) =&gt; s.select);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 | const health = useHealthStore((s) =&gt; s.health); | Assignment / declaration | Sets or initializes state with const health = useHealthStore((s) =&gt; s.health);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | if (status === "error" \|\| (status === "ready" && !active)) { | Branch, loop or handler | Controls the following block with if (status === "error" \|\| (status === "ready" && !active)) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 31 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 32 | &lt;div className="robot-selector robot-selector--error" title={error ?? undefined}&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="robot-selector robot-selector--error" title={error ?? undefined}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 | &lt;span className="robot-selector__label"&gt;Active robot&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="robot-selector__label"&gt;Active robot&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | &lt;span className="robot-selector__problem" role="alert"&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="robot-selector__problem" role="alert"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | {error ?? "Active robot unknown"} | Statement / continuation | Contributes {error ?? "Active robot unknown"} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 37 | &lt;button type="button" className="btn btn--sm robot-selector__retry" onClick={() =&gt; void load()}&gt; | Assignment / declaration | Sets or initializes state with &lt;button type="button" className="btn btn--sm robot-selector__retry" onClick={() =&gt; void load()}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | Retry | Statement / continuation | Contributes Retry to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | &lt;/button&gt; | JSX or markup | Contributes &lt;/button&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 40 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 41 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | if (!active) { | Branch, loop or handler | Controls the following block with if (!active) {. | Can change which calls and state updates execute. | Enclosing implementation |
| 45 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 46 | &lt;div className="robot-selector" aria-busy="true"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="robot-selector" aria-busy="true"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 | &lt;span className="robot-selector__label"&gt;Active robot&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="robot-selector__label"&gt;Active robot&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 | &lt;span className="robot-selector__loading"&gt;Loading robots…&lt;/span&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="robot-selector__loading"&gt;Loading robots…&lt;/span&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 50 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | const blocked = robots.map(selectionBlockReason).filter((r): r is string =&gt; r !== null); | Assignment / declaration | Sets or initializes state with const blocked = robots.map(selectionBlockReason).filter((r): r is string =&gt; r !== null);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 | const optionLabel = (robot: RobotDescriptor) =&gt; { | Assignment / declaration | Sets or initializes state with const optionLabel = (robot: RobotDescriptor) =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 | if (!robot.selectable) return `${robot.name} (${integrationLabel(robot.integration_state)})`; | Branch, loop or handler | Controls the following block with if (!robot.selectable) return `${robot.name} (${integrationLabel(robot.integration_state)})`;. | Can change which calls and state updates execute. | Enclosing implementation |
| 56 | const status = robotHealth(health, robot.id)?.status; | Assignment / declaration | Sets or initializes state with const status = robotHealth(health, robot.id)?.status;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 57 | return status ? `${robot.name} · ${titleLabel(status)}` : robot.name; | Control transfer | Executes return status ? `${robot.name} · ${titleLabel(status)}` : robot.name; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 58 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 | const optionTitle = (robot: RobotDescriptor) =&gt; { | Assignment / declaration | Sets or initializes state with const optionTitle = (robot: RobotDescriptor) =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 60 | const blockedBy = selectionBlockReason(robot); | Assignment / declaration | Sets or initializes state with const blockedBy = selectionBlockReason(robot);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 61 | if (blockedBy) return blockedBy; | Branch, loop or handler | Controls the following block with if (blockedBy) return blockedBy;. | Can change which calls and state updates execute. | Enclosing implementation |
| 62 | const entry = robotHealth(health, robot.id); | Assignment / declaration | Sets or initializes state with const entry = robotHealth(health, robot.id);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | return entry ? `${entry.name}: ${titleLabel(entry.status)}. ${entry.detail}` : undefined; | Control transfer | Executes return entry ? `${entry.name}: ${titleLabel(entry.status)}. ${entry.detail}` : undefined; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 64 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 | const pendingCount = robots.filter((r) =&gt; r.integration_state === "integration_pending").length; | Assignment / declaration | Sets or initializes state with const pendingCount = robots.filter((r) =&gt; r.integration_state === "integration_pending").length;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 68 | &lt;div className="robot-selector" aria-busy={pending !== null}&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="robot-selector" aria-busy={pending !== null}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 69 | &lt;label className="robot-selector__label" htmlFor="active-robot-select"&gt; | Assignment / declaration | Sets or initializes state with &lt;label className="robot-selector__label" htmlFor="active-robot-select"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 70 | Active robot | Statement / continuation | Contributes Active robot to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | &lt;/label&gt; | JSX or markup | Contributes &lt;/label&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 72 | &lt;div className="robot-selector__row"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="robot-selector__row"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 73 | &lt;select | JSX or markup | Contributes &lt;select to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 74 | id="active-robot-select" | Assignment / declaration | Sets or initializes state with id="active-robot-select". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 75 | className="select select--sm robot-selector__select" | Assignment / declaration | Sets or initializes state with className="select select--sm robot-selector__select". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 76 | value={active.id} | Assignment / declaration | Sets or initializes state with value={active.id}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 77 | disabled={pending !== null} | Assignment / declaration | Sets or initializes state with disabled={pending !== null}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 78 | title={[SCOPE_NOTE, ...blocked].join("\\n")} | Assignment / declaration | Sets or initializes state with title={[SCOPE_NOTE, ...blocked].join("\\n")}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 79 | onChange={(event) =&gt; void select(event.target.value as RobotId)} | Assignment / declaration | Sets or initializes state with onChange={(event) =&gt; void select(event.target.value as RobotId)}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 80 | &gt; | Statement / continuation | Contributes &gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | {robots.map((robot) =&gt; ( | Call, signature or argument list | Uses robots.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | robots.map |
| 82 | &lt;option key={robot.id} value={robot.id} disabled={!robot.selectable} title={optionTitle(robot)}&gt; | Assignment / declaration | Sets or initializes state with &lt;option key={robot.id} value={robot.id} disabled={!robot.selectable} title={optionTitle(robot)}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 83 | {optionLabel(robot)} | Call, signature or argument list | Uses optionLabel in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | optionLabel |
| 84 | &lt;/option&gt; | JSX or markup | Contributes &lt;/option&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 85 | ))} | Statement / continuation | Contributes ))} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | &lt;/select&gt; | JSX or markup | Contributes &lt;/select&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 87 | {pendingCount &gt; 0 && ( | Statement / continuation | Contributes {pendingCount &gt; 0 && ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | &lt;StatusBadge | JSX or markup | Contributes &lt;StatusBadge to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 89 | state="INTEGRATION_PENDING" | Assignment / declaration | Sets or initializes state with state="INTEGRATION_PENDING". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 90 | size="sm" | Assignment / declaration | Sets or initializes state with size="sm". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 91 | label={`${pendingCount} PENDING`} | Assignment / declaration | Sets or initializes state with label={`${pendingCount} PENDING`}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 92 | title={blocked.join("\\n")} | Assignment / declaration | Sets or initializes state with title={blocked.join("\\n")}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 93 | /&gt; | Statement / continuation | Contributes /&gt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 96 | {selectError ? ( | Statement / continuation | Contributes {selectError ? ( to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | &lt;span className="robot-selector__error" role="alert" title={selectError}&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="robot-selector__error" role="alert" title={selectError}&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 98 | {selectError} | Statement / continuation | Contributes {selectError} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 100 | ) : ( | Call, signature or argument list | Uses : in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | : |
| 101 | &lt;span className="robot-selector__meta"&gt; | Assignment / declaration | Sets or initializes state with &lt;span className="robot-selector__meta"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 102 | {pending ? "Switching…" : `${active.manufacturer} · ${active.model}`} | Statement / continuation | Contributes {pending ? "Switching…" : `${active.manufacturer} · ${active.model}`} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | &lt;/span&gt; | JSX or markup | Contributes &lt;/span&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 104 | )} | Statement / continuation | Contributes )} to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 106 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-73bd1bda033be6"></a>

#### 10.464 Booster_T2/dashboard/frontend/src/components/SectionHeader.tsx

- Package and format — · tsx · browser / Node.js build. 10 lines.
- Role SectionHeader — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```tsx
    1  import type { ReactNode } from "react";
    2  
    3  export function SectionHeader({ title, meta }: { title: string; meta?: ReactNode }) {
    4    return (
    5      <div className="section-header">
    6        <h3 className="section-header__title">{title}</h3>
    7        {meta && <div className="section-header__meta">{meta}</div>}
    8      </div>
    9    );
   10  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import type { ReactNode } from "react"; | Statement / continuation | Contributes import type { ReactNode } from "react"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | export function SectionHeader({ title, meta }: { title: string; meta?: ReactNode }) { | Type, namespace or function declaration | Introduces export function SectionHeader({ title, meta }: { title: string; meta?: ReactNode }) {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 4 | return ( | Control transfer | Executes return ( to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 5 | &lt;div className="section-header"&gt; | Assignment / declaration | Sets or initializes state with &lt;div className="section-header"&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 6 | &lt;h3 className="section-header__title"&gt;{title}&lt;/h3&gt; | Assignment / declaration | Sets or initializes state with &lt;h3 className="section-header__title"&gt;{title}&lt;/h3&gt;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 7 | {meta && &lt;div className="section-header__meta"&gt;{meta}&lt;/div&gt;} | Assignment / declaration | Sets or initializes state with {meta && &lt;div className="section-header__meta"&gt;{meta}&lt;/div&gt;}. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 8 | &lt;/div&gt; | JSX or markup | Contributes &lt;/div&gt; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 9 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

