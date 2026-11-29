from unittest_print import print_results, print_test
from functions import get_counts_strings, get_occurrences_counts,minMaxAvg,\
      update_with_first_removing
numbers = [10, 5, 8, 11, 100]
exp_min_max_avg = {"min": min(numbers), "max": max(numbers),\
                    "avg": int(sum(numbers)/len(numbers) + 0.5)}
occ_input = ["lmn", "vs", "y", "y", "ab", "a", "lmn", "lmn"]
exp_occ_output = ["lmn=>3", "y=>2", "a=>1", "ab=>1", "vs=>1"]
exp_count_str_output: dict[int, list[str]] = {3:["lmn"], 2:["y"], 1:["a","ab","vs"]} 
cache_lim = 3
cache = {"a":10, "b":20}
exp_cache_add_c = {"a":10, "b":20, "c":30}
exp_cache_update_a = {"a":40, "b":20, "c":30}
exp_cache_add_d = {"b":20, "c":30, "d":40}
print_test(f"dictionary with min / max / avg values of {numbers}", exp_min_max_avg, \
           minMaxAvg(numbers))
print_test(f"get occurrences of the list {occ_input}", exp_occ_output,\
            get_occurrences_counts(occ_input))
print_test(f"get dictionary of counts with assotiated\
 list of strings for input: {occ_input}", exp_count_str_output,\
                  get_counts_strings(occ_input) )
cache1 = cache.copy()
update_with_first_removing(cache,("c", 30), 3 )
print_test(f"add new entry into cache {cache1}\
 with no exeeding limit {cache_lim}",exp_cache_add_c,\
      cache)
cache1 = cache.copy()
update_with_first_removing(cache, ("a",40), cache_lim)
print_test(f"update existing entry of cache {cache1}", exp_cache_update_a,\
 cache)
cache1 = cache.copy()
update_with_first_removing(cache, ("d",40), cache_lim)
print_test(f"add new entry into cache {cache1}\
 with exeeding limit {cache_lim}",exp_cache_add_d,\
      cache)
print_results()
