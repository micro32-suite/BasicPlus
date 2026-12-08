# Rendimiento en placa: s31, idf61 frente a idf611_sinzc

- idf61: 2026-12-08 12:05, [   51] === boot ESP32-S31 === | [  367] boot: imagen de DOS nucleos
- idf611_sinzc: 2026-12-08 13:09, [   51] === boot ESP32-S31 === | [  377] boot: imagen de DOS nucleos
- cada programa, 2 veces; los tiempos son la media; «idf61 → idf611_sinzc» y el cambio (negativo = idf611_sinzc más rápido)

| programa | lo que mide | idf61 | idf611_sinzc | cambio |
|---|---|---|---|---|
| arraybench | bubbleSort( #  elems)    no-native: # s   sum = # | 590.5 ms | 400.5 ms | -32 % |
| arraybench | bubbleSortNative( #  elems)  native: # s   sum = # | 589.5 ms | 400.0 ms | -32 % |
| arraybench | **el RUN entero** | 1192 ms | 810 ms | -32 % |
| fibobench | fibo(#)*#      no-native: # s  total = # | 21378.0 ms | 15035.5 ms | -30 % |
| fibobench | fiboNative(#)*#    native: # s  total = # | 21360.0 ms | 15035.5 ms | -30 % |
| fibobench | **el RUN entero** | 42743 ms | 30076 ms | -30 % |
| floatbench | piLeibniz( # )    no-native: # s   π ≈ # | 2392.5 ms | 1667.5 ms | -30 % |
| floatbench | piLeibnizNative( # )  native: # s   π ≈ # | 2382.5 ms | 1674.0 ms | -30 % |
| floatbench | **el RUN entero** | 4780 ms | 3346 ms | -30 % |
| intbench | intOps(#) x #         no-native: # s  result = # | 1181.0 ms | 817.0 ms | -31 % |
| intbench | intOpsNative(#) x #        native: # s  result = # | 1179.0 ms | 818.0 ms | -31 % |
| intbench | **el RUN entero** | 2364 ms | 1639 ms | -31 % |
| sortbench | bubble    no-native: # s   a[#..#]= # # # | 1328.5 ms | 899.5 ms | -32 % |
| sortbench | bubble       native: # s   a[#..#]= # # # | 1324.0 ms | 900.0 ms | -32 % |
| sortbench | insertion no-native: # s   a[#..#]= # # # | 729.0 ms | 501.0 ms | -31 % |
| sortbench | insertion    native: # s   a[#..#]= # # # | 730.5 ms | 496.0 ms | -32 % |
| sortbench | selection no-native: # s   a[#..#]= # # # | 544.0 ms | 375.0 ms | -31 % |
| sortbench | selection    native: # s   a[#..#]= # # # | 545.5 ms | 374.5 ms | -31 % |
| sortbench | **el RUN entero** | 5223 ms | 3562 ms | -32 % |
| stringbench | strScan       x #   no-native: # s  result = # | 161916.0 ms | 112010.5 ms | -31 % |
| stringbench | strScanNative x #      native: # s  result = # | 162155.5 ms | 112389.5 ms | -31 % |
| stringbench | **el RUN entero** | 324075 ms | 224404 ms | -31 % |
| sumbench | sumArray( # ) x #       no-native: # s   sum = # | 2290.5 ms | 1583.0 ms | -31 % |
| sumbench | sumArrayNative( # ) x #     native: # s   sum = # | 2281.0 ms | 1575.0 ms | -31 % |
| sumbench | timedSumNative self-measured: # s | 2281.5 ms | 1577.5 ms | -31 % |
| sumbench | **el RUN entero** | 6904 ms | 4771 ms | -31 % |
| Bench | fib(#) interp =  #  in  #  ms | 8128.5 ms | 5745.5 ms | -29 % |
| Bench | fib(#) AOT    =  #  in  #  ms | 8119.5 ms | 5746.0 ms | -29 % |
| Bench | **el RUN entero** | 16251 ms | 11496 ms | -29 % |
| AllocBench | RESULTADO asignaciones:  # ; vivos:  # ; tiempo:  #  ms; vueltas:  # | 3093.0 ms | 3401.0 ms | +10 % |
| AllocBench | **el RUN entero** | 3121 ms | 3427 ms | +10 % |
| PrintBench | RESULTADO sin print:  #  ms; con print:  #  ms; lineas:  # ; suma:  # | 14.0 ms | 10.0 ms | -29 % |
| PrintBench | **el RUN entero** | 20931 ms | 20926 ms | -0 % |
| VivoLargo | vivo  # :  #  ms | 2388.5 ms | 958.0 ms | -60 % |
| VivoLargo | vivo  # :  #  ms | 4779.5 ms | 1920.5 ms | -60 % |
| VivoLargo | vivo  # :  #  ms | 7170.0 ms | 2885.5 ms | -60 % |
| VivoLargo | vivo  # :  #  ms | 9563.5 ms | 3847.0 ms | -60 % |
| VivoLargo | vivo  # :  #  ms | 11958.0 ms | 4809.0 ms | -60 % |
| VivoLargo | vivo  # :  #  ms | 14351.0 ms | 5770.5 ms | -60 % |
| VivoLargo | vivo  # :  #  ms | 16744.0 ms | 6731.0 ms | -60 % |
| VivoLargo | vivo  # :  #  ms | 19137.0 ms | 7696.5 ms | -60 % |
| VivoLargo | vivo  # :  #  ms | 21529.5 ms | 8662.0 ms | -60 % |
| VivoLargo | vivo  # :  #  ms | 23920.5 ms | 9626.0 ms | -60 % |
| VivoLargo | vivo  # :  #  ms | 26312.5 ms | 10591.0 ms | -60 % |
| VivoLargo | vivo  # :  #  ms | 28702.5 ms | 11556.0 ms | -60 % |
| VivoLargo | **el RUN entero** | 30004 ms | 30004 ms | -0 % |
| BenchMem | secuencial  #  lecturas =  #  ms  (suma  # ) | 5367.5 ms | 3718.0 ms | -31 % |
| BenchMem | disperso    #  lecturas =  #  ms  (suma  # ) | 5695.5 ms | 3981.5 ms | -30 % |
| BenchMem | **el RUN entero** | 11328 ms | 7886 ms | -30 % |
