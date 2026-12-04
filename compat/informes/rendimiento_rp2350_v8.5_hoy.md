# Rendimiento en placa: rp2350, v8.5 frente a hoy

- v8.5: 2026-12-04 06:53, [    0] boot: imagen M (la VM caliente en la SRAM), pasada por P | [    0] boot: imagen de DOS nucleos
- hoy: 2026-12-04 07:20, [    0] boot: imagen M (la VM caliente en la SRAM), pasada por P | [    0] boot: imagen de DOS nucleos
- cada programa, 2 veces; los tiempos son la media; «v8.5 → hoy» y el cambio (negativo = hoy más rápido)

| programa | lo que mide | v8.5 | hoy | cambio |
|---|---|---|---|---|
| arraybench | bubbleSort( #  elems)    no-native: # s   sum = # | 608.0 ms | 601.0 ms | -1 % |
| arraybench | bubbleSortNative( #  elems)  native: # s   sum = # | 608.5 ms | 600.5 ms | -1 % |
| arraybench | **el RUN entero** | 1240 ms | 1225 ms | -1 % |
| fibobench | fibo(#)*#      no-native: # s  total = # | 24451.0 ms | 24139.0 ms | -1 % |
| fibobench | fiboNative(#)*#    native: # s  total = # | 24787.0 ms | 24140.0 ms | -3 % |
| fibobench | **el RUN entero** | 49252 ms | 48294 ms | -2 % |
| floatbench | piLeibniz( # )    no-native: # s   π ≈ # | 2588.5 ms | 2547.0 ms | -2 % |
| floatbench | piLeibnizNative( # )  native: # s   π ≈ # | 2591.5 ms | 2549.0 ms | -2 % |
| floatbench | **el RUN entero** | 5194 ms | 5110 ms | -2 % |
| intbench | intOps(#) x #         no-native: # s  result = # | 1387.5 ms | 1363.0 ms | -2 % |
| intbench | intOpsNative(#) x #        native: # s  result = # | 1390.0 ms | 1364.0 ms | -2 % |
| intbench | **el RUN entero** | 2792 ms | 2742 ms | -2 % |
| sortbench | bubble    no-native: # s   a[#..#]= # # # | 1370.0 ms | 1351.0 ms | -1 % |
| sortbench | bubble       native: # s   a[#..#]= # # # | 1371.5 ms | 1353.0 ms | -1 % |
| sortbench | insertion no-native: # s   a[#..#]= # # # | 764.5 ms | 754.0 ms | -1 % |
| sortbench | insertion    native: # s   a[#..#]= # # # | 764.0 ms | 754.0 ms | -1 % |
| sortbench | selection no-native: # s   a[#..#]= # # # | 581.5 ms | 574.0 ms | -1 % |
| sortbench | selection    native: # s   a[#..#]= # # # | 581.5 ms | 574.5 ms | -1 % |
| sortbench | **el RUN entero** | 5468 ms | 5394 ms | -1 % |
| stringbench | strScan       x #   no-native: # s  result = # | 175967.0 ms | 173823.0 ms | -1 % |
| stringbench | strScanNative x #      native: # s  result = # | 175973.5 ms | 173830.0 ms | -1 % |
| stringbench | **el RUN entero** | 351955 ms | 347667 ms | -1 % |
| sumbench | sumArray( # ) x #       no-native: # s   sum = # | 2459.5 ms | 2427.5 ms | -1 % |
| sumbench | sumArrayNative( # ) x #     native: # s   sum = # | 2460.5 ms | 2428.0 ms | -1 % |
| sumbench | timedSumNative self-measured: # s | 2460.0 ms | 2428.0 ms | -1 % |
| sumbench | **el RUN entero** | 7447 ms | 7350 ms | -1 % |
| Bench | fib(#) interp =  #  in  #  ms | 9411.5 ms | 9215.0 ms | -2 % |
| Bench | fib(#) AOT    =  #  in  #  ms | 9332.0 ms | 9215.0 ms | -1 % |
| Bench | **el RUN entero** | 18758 ms | 18444 ms | -2 % |
| AllocBench | RESULTADO asignaciones:  # ; vivos:  # ; tiempo:  #  ms; vueltas:  # | 2124.0 ms | 2111.0 ms | -1 % |
| AllocBench | **el RUN entero** | 2155 ms | 2143 ms | -1 % |
| PrintBench | RESULTADO sin print:  #  ms; con print:  #  ms; lineas:  # ; suma:  # | 15.5 ms | 14.5 ms | -6 % |
| PrintBench | **el RUN entero** | 642 ms | 707 ms | +10 % |
| VivoLargo | vivo  # :  #  ms | 1346.0 ms | 1330.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 2694.0 ms | 2661.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 4041.0 ms | 3991.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 5387.5 ms | 5322.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 6734.5 ms | 6653.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 8081.5 ms | 7983.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 9428.5 ms | 9313.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 10776.0 ms | 10644.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 12123.0 ms | 11975.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 13470.0 ms | 13305.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 14817.0 ms | 14636.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 16164.5 ms | 15966.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 17512.5 ms | 17297.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 18859.5 ms | 18628.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 20207.5 ms | 19958.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 21555.0 ms | 21289.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 22903.0 ms | 22620.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 24250.0 ms | 23950.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 25598.0 ms | 25281.5 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 26945.5 ms | 26612.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 28293.0 ms | 27943.0 ms | -1 % |
| VivoLargo | vivo  # :  #  ms | 29640.5 ms | 29273.5 ms | -1 % |
| VivoLargo | **el RUN entero** | 30014 ms | 30013 ms | -0 % |
| BenchMem | secuencial  #  lecturas =  #  ms  (suma  # ) | 5836.5 ms | 5761.0 ms | -1 % |
| BenchMem | disperso    #  lecturas =  #  ms  (suma  # ) | 6086.0 ms | 6013.0 ms | -1 % |
| BenchMem | **el RUN entero** | 12246 ms | 12092 ms | -1 % |
