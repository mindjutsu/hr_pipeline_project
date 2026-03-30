import cleaning_module as cm
import myStatistical as ms

def run(file: str):
    # open file using file I/O and read it into the `data` list
    file_obj= open(file)
    data = file_obj.readlines()

    cleaned_list, removed_values = cm.clean_heartrate_data(data) # `clean_heartrate_data` cleans the data and remove invalid entries
    print("The cleaned list is",cleaned_list)
    print("The removed items are",removed_values)

        
    
    # calculate the average, median, and range of this file using the functions you've wrote
    
    # print(median(clean_heartrate_data(data)))
    print("The average of the data is:",ms.dt_average(cleaned_list))
    print("The median of the data is:",ms.median(cleaned_list))
    print("The data range of the data is:",ms.data_range(cleaned_list))

    # print out your data quality measure to the console

    # print out your descriptive statistics to the console
    


if __name__ == "__main__":
    run("data/phase0.txt")
    #run("data/phase1.txt")
    #run("data/phase2.txt")
    #run("data/phase3.txt")
