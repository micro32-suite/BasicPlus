# Rendimiento en placa: p4, v8.5 frente a hoy

- v8.5: 2026-12-04 06:53, [   52] === boot ESP32-P4 === | [  358] boot: imagen de DOS nucleos
- hoy: 2026-12-04 07:18, [   51] === boot ESP32-P4 === | [  441] boot: imagen de DOS nucleos
- cada programa, 2 veces; los tiempos son la media; «v8.5 → hoy» y el cambio (negativo = hoy más rápido)

| programa | lo que mide | v8.5 | hoy | cambio |
|---|---|---|---|---|
| arraybench | bubbleSort( #  elems)    no-native: # s   sum = # | 528.0 ms | 526.0 ms | -0 % |
| arraybench | bubbleSortNative( #  elems)  native: # s   sum = # | 527.5 ms | 525.5 ms | -0 % |
| arraybench | **el RUN entero** | 1071 ms | 1068 ms | -0 % |
| fibobench | fibo(#)*#      no-native: # s  total = # | 19056.5 ms | 19013.5 ms | -0 % |
| fibobench | fiboNative(#)*#    native: # s  total = # | 19032.5 ms | 18984.0 ms | -0 % |
| fibobench | **el RUN entero** | 38098 ms | 38006 ms | -0 % |
| floatbench | piLeibniz( # )    no-native: # s   π ≈ # | 2153.5 ms | 2147.5 ms | -0 % |
| floatbench | piLeibnizNative( # )  native: # s   π ≈ # | 2144.0 ms | 2141.0 ms | -0 % |
| floatbench | **el RUN entero** | 4306 ms | 4298 ms | -0 % |
| intbench | intOps(#) x #         no-native: # s  result = # | 1053.0 ms | 1048.0 ms | -0 % |
| intbench | intOpsNative(#) x #        native: # s  result = # | 1053.5 ms | 1047.0 ms | -1 % |
| intbench | **el RUN entero** | 2116 ms | 2103 ms | -1 % |
| sortbench | bubble    no-native: # s   a[#..#]= # # # | 1188.0 ms | 1181.5 ms | -1 % |
| sortbench | bubble       native: # s   a[#..#]= # # # | 1184.0 ms | 1178.0 ms | -1 % |
| sortbench | insertion no-native: # s   a[#..#]= # # # | 650.0 ms | 647.0 ms | -0 % |
| sortbench | insertion    native: # s   a[#..#]= # # # | 651.5 ms | 649.5 ms | -0 % |
| sortbench | selection no-native: # s   a[#..#]= # # # | 488.5 ms | 486.5 ms | -0 % |
| sortbench | selection    native: # s   a[#..#]= # # # | 489.5 ms | 487.0 ms | -1 % |
| sortbench | **el RUN entero** | 4676 ms | 4655 ms | -0 % |
| stringbench | strScan       x #   no-native: # s  result = # | 140598.0 ms | 137468.0 ms | -2 % |
| stringbench | strScanNative x #      native: # s  result = # | 141053.5 ms | 137729.0 ms | -2 % |
| stringbench | **el RUN entero** | 281660 ms | 275206 ms | -2 % |
| sumbench | sumArray( # ) x #       no-native: # s   sum = # | 2056.0 ms | 2039.5 ms | -1 % |
| sumbench | sumArrayNative( # ) x #     native: # s   sum = # | 2050.5 ms | 2039.5 ms | -1 % |
| sumbench | timedSumNative self-measured: # s | 2050.5 ms | 2039.0 ms | -1 % |
| sumbench | **el RUN entero** | 6206 ms | 6168 ms | -1 % |
| Bench | fib(#) interp =  #  in  #  ms | 7317.5 ms | 7288.0 ms | -0 % |
| Bench | fib(#) AOT    =  #  in  #  ms | 34.0 ms | 34.0 ms | +0 % |
| Bench | **el RUN entero** | 7360 ms | 7330 ms | -0 % |
| AllocBench | RESULTADO asignaciones:  # ; vivos:  # ; tiempo:  #  ms; vueltas:  # | 1256.0 ms | 1257.0 ms | +0 % |
| AllocBench | **el RUN entero** | 1278 ms | 1278 ms | +0 % |
| PrintBench | RESULTADO sin print:  #  ms; con print:  #  ms; lineas:  # ; suma:  # | 13.0 ms | 13.0 ms | +0 % |
| PrintBench | **el RUN entero** | 20934 ms | 20935 ms | +0 % |
| VivoLargo | vivo  # :  #  ms | 1158.5 ms | 1168.0 ms | +1 % |
| VivoLargo | vivo  # :  #  ms | 2315.0 ms | 2336.0 ms | +1 % |
| VivoLargo | vivo  # :  #  ms | 3471.5 ms | 3503.5 ms | +1 % |
| VivoLargo | vivo  # :  #  ms | 4628.5 ms | 4671.5 ms | +1 % |
| VivoLargo | vivo  # :  #  ms | 5785.5 ms | 5840.0 ms | +1 % |
| VivoLargo | vivo  # :  #  ms | 6941.5 ms | 7006.5 ms | +1 % |
| VivoLargo | vivo  # :  #  ms | 8097.0 ms | 8174.0 ms | +1 % |
| VivoLargo | vivo  # :  #  ms | 9254.5 ms | 9341.5 ms | +1 % |
| VivoLargo | vivo  # :  #  ms | 10411.0 ms | 10510.5 ms | +1 % |
| VivoLargo | vivo  # :  #  ms | 11566.5 ms | 11678.5 ms | +1 % |
| VivoLargo | vivo  # :  #  ms | 12724.0 ms | 12847.5 ms | +1 % |
| VivoLargo | vivo  # :  #  ms | 13882.5 ms | 14017.5 ms | +1 % |
| VivoLargo | vivo  # :  #  ms | 15040.5 ms | 15187.0 ms | +1 % |
| VivoLargo | vivo  # :  #  ms | 16198.5 ms | 16355.0 ms | +1 % |
| VivoLargo | vivo  # :  #  ms | 17356.0 ms | 17523.0 ms | +1 % |
| VivoLargo | vivo  # :  #  ms | 18513.0 ms | 18690.0 ms | +1 % |
| VivoLargo | vivo  # :  #  ms | 19670.0 ms | 19857.5 ms | +1 % |
| VivoLargo | vivo  # :  #  ms | 20828.5 ms | 21024.5 ms | +1 % |
| VivoLargo | vivo  # :  #  ms | 21985.5 ms | 22191.5 ms | +1 % |
| VivoLargo | vivo  # :  #  ms | 23141.5 ms | 23357.0 ms | +1 % |
| VivoLargo | vivo  # :  #  ms | 24297.5 ms | 24523.5 ms | +1 % |
| VivoLargo | vivo  # :  #  ms | 25453.0 ms | 25690.0 ms | +1 % |
| VivoLargo | vivo  # :  #  ms | 26609.5 ms | 26859.5 ms | +1 % |
| VivoLargo | vivo  # :  #  ms | 27767.0 ms | 28026.5 ms | +1 % |
| VivoLargo | vivo  # :  #  ms | 28924.5 ms | 29195.0 ms | +1 % |
| VivoLargo | **el RUN entero** | 30008 ms | 30008 ms | +0 % |
| BenchMem | secuencial  #  lecturas =  #  ms  (suma  # ) | 4819.5 ms | 4797.5 ms | -0 % |
| BenchMem | disperso    #  lecturas =  #  ms  (suma  # ) | 4970.0 ms | 4954.5 ms | -0 % |
| BenchMem | **el RUN entero** | 10032 ms | 9994 ms | -0 % |
