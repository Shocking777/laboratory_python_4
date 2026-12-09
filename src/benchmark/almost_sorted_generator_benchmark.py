import csv

from src.bubble_sort import bubble_sort_function
from src.generators.almost_sorted_generator import alm_sor_gen
from src.generators.generator_with_a_large_number_of_duplicates import random_gen_dupl
from src.generators.inverted_sorted_generator import inv_sor_gen
from src.generators.random_generatir import random_gen
from src.generators.sorted_generator import sorted_gen
from src.quick_sort import quick_sort

from .function_benchmark import benchmark

with open("benchmark_results.csv","w",newline="",encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow(["Generator","Amount","Bubble_sort","Quick_sort"])

    for amount in [100,1000,10000]:
        result = alm_sor_gen(amount,67)

        bubble_time = benchmark(bubble_sort_function,result)
        quick_time = benchmark(quick_sort,result)

        writer.writerow(["Almost_sorted_gen",amount,bubble_time,quick_time])

    for amount in [100,1000,10000]:
        result = random_gen_dupl(amount,67)

        bubble_time = benchmark(bubble_sort_function,result)
        quick_time = benchmark(quick_sort,result)

        writer.writerow(["With_duplicates_gen",amount,bubble_time,quick_time])

    for amount in [100,1000,10000]:
        result = inv_sor_gen(amount)

        bubble_time = benchmark(bubble_sort_function,result)
        quick_time = benchmark(quick_sort,result)

        writer.writerow(["Inverted_sorted_gen",amount,bubble_time,quick_time])

    for amount in [100,1000,10000]:
        result = random_gen(amount,67)

        bubble_time = benchmark(bubble_sort_function,result)
        quick_time = benchmark(quick_sort,result)

        writer.writerow(["Random_gen",amount,bubble_time,quick_time])

    for amount in [100,1000,10000]:
        result = sorted_gen(amount)

        bubble_time = benchmark(bubble_sort_function,result)
        quick_time = benchmark(quick_sort,result)

        writer.writerow(["Sorted_gen",amount,bubble_time,quick_time])
