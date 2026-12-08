# Rendimiento en placa: p4, idf61 frente a idf611

- idf61: 2026-12-08 13:01, [   52] === boot ESP32-P4 === | [  476] boot: imagen de DOS nucleos
- idf611: 2026-12-08 13:16, [   52] === boot ESP32-P4 === | [ 2171] boot: imagen de DOS nucleos
- cada programa, 2 veces; los tiempos son la media; «idf61 → idf611» y el cambio (negativo = idf611 más rápido)

| programa | lo que mide | idf61 | idf611 | cambio |
|---|---|---|---|---|
| arraybench | bubbleSort( #  elems)    no-native: # s   sum = # | 516.0 ms | 531.0 ms | +3 % |
| arraybench | bubbleSortNative( #  elems)  native: # s   sum = # | 515.5 ms | 530.5 ms | +3 % |
| arraybench | **el RUN entero** | 1047 ms | 1078 ms | +3 % |
| fibobench | fibo(#)*#      no-native: # s  total = # | 18567.0 ms | 19183.5 ms | +3 % |
| fibobench | fiboNative(#)*#    native: # s  total = # | 18540.0 ms | 19161.5 ms | +3 % |
| fibobench | **el RUN entero** | 37116 ms | 38354 ms | +3 % |
| floatbench | piLeibniz( # )    no-native: # s   π ≈ # | 2096.0 ms | 2172.0 ms | +4 % |
| floatbench | piLeibnizNative( # )  native: # s   π ≈ # | 2088.0 ms | 2165.5 ms | +4 % |
| floatbench | **el RUN entero** | 4192 ms | 4346 ms | +4 % |
| intbench | intOps(#) x #         no-native: # s  result = # | 1025.5 ms | 1060.0 ms | +3 % |
| intbench | intOpsNative(#) x #        native: # s  result = # | 1026.0 ms | 1060.0 ms | +3 % |
| intbench | **el RUN entero** | 2060 ms | 2128 ms | +3 % |
| sortbench | bubble    no-native: # s   a[#..#]= # # # | 1159.0 ms | 1195.5 ms | +3 % |
| sortbench | bubble       native: # s   a[#..#]= # # # | 1157.5 ms | 1193.0 ms | +3 % |
| sortbench | insertion no-native: # s   a[#..#]= # # # | 635.5 ms | 655.5 ms | +3 % |
| sortbench | insertion    native: # s   a[#..#]= # # # | 637.5 ms | 656.0 ms | +3 % |
| sortbench | selection no-native: # s   a[#..#]= # # # | 479.5 ms | 491.5 ms | +3 % |
| sortbench | selection    native: # s   a[#..#]= # # # | 480.0 ms | 493.5 ms | +3 % |
| sortbench | **el RUN entero** | 4574 ms | 4708 ms | +3 % |
| stringbench | strScan       x #   no-native: # s  result = # | 135232.0 ms | 139498.0 ms | +3 % |
| stringbench | strScanNative x #      native: # s  result = # | 135693.5 ms | 139462.0 ms | +3 % |
| stringbench | **el RUN entero** | 270934 ms | 278970 ms | +3 % |
| sumbench | sumArray( # ) x #       no-native: # s   sum = # | 1994.5 ms | 2071.5 ms | +4 % |
| sumbench | sumArrayNative( # ) x #     native: # s   sum = # | 1993.5 ms | 2065.0 ms | +4 % |
| sumbench | timedSumNative self-measured: # s | 1994.5 ms | 2065.0 ms | +4 % |
| sumbench | **el RUN entero** | 6032 ms | 6251 ms | +4 % |
| Bench | fib(#) interp =  #  in  #  ms | 7120.5 ms | 7364.5 ms | +3 % |
| Bench | fib(#) AOT    =  #  in  #  ms | 33.0 ms | 33.0 ms | +0 % |
| Bench | **el RUN entero** | 7162 ms | 7406 ms | +3 % |
| AllocBench | RESULTADO asignaciones:  # ; vivos:  # ; tiempo:  #  ms; vueltas:  # | 1257.5 ms | 1267.0 ms | +1 % |
| AllocBench | **el RUN entero** | 1280 ms | 1289 ms | +1 % |
| PrintBench | RESULTADO sin print:  #  ms; con print:  #  ms; lineas:  # ; suma:  # | 12.0 ms | 13.0 ms | +8 % |
| PrintBench | **el RUN entero** | 20934 ms | 20934 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 1133.0 ms | 1153.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 2266.0 ms | 2306.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 3398.5 ms | 3459.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 4532.0 ms | 4613.0 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 5666.0 ms | 5767.0 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 6798.5 ms | 6921.0 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 7930.5 ms | 8074.0 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 9062.0 ms | 9228.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 10194.5 ms | 10382.0 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 11326.5 ms | 11535.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 12460.5 ms | 12689.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 13595.5 ms | 13843.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 14730.0 ms | 14997.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 15864.5 ms | 16151.0 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 16997.5 ms | 17305.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 18131.0 ms | 18459.0 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 19263.5 ms | 19612.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 20396.0 ms | 20765.0 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 21528.5 ms | 21918.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 22661.5 ms | 23071.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 23795.0 ms | 24226.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 24927.0 ms | 25379.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 26060.0 ms | 26532.5 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 27192.0 ms | 27687.0 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 28324.5 ms | 28840.0 ms | +2 % |
| VivoLargo | vivo  # :  #  ms | 29457.0 ms | 29994.0 ms | +2 % |
| VivoLargo | **el RUN entero** | 30008 ms | 30010 ms | +0 % |
| BenchMem | secuencial  #  lecturas =  #  ms  (suma  # ) | 4699.5 ms | 4857.0 ms | +3 % |
| BenchMem | disperso    #  lecturas =  #  ms  (suma  # ) | 4860.0 ms | 5011.5 ms | +3 % |
| BenchMem | **el RUN entero** | 9797 ms | 10113 ms | +3 % |
