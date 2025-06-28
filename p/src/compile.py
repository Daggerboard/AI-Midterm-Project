import os  # import os module
import pandas as pd
import sys

def get_files(directory):
    '''
    Input: 
    directory: The path to folder that contains all of the experiment results.
    
    Output:
    list_of_files: An array containing all of the csv file paths
    '''
    list_of_files = []
    for entry in os.scandir(directory):
        type = entry.name[-3:]
        if type == "csv":
            list_of_files.append(entry.name)

    # sort the files by proper numerical order for potential use
    list_of_files.sort(key=lambda f: int(''.join(filter(str.isdigit, f))))

    return list_of_files

def get_average_and_highest_fitness(directory,list_of_files):
    '''
    Input:
    directory: The path to folder that contains all of the experiment results.
    list_of_files: An array containing all of the csv file paths

    Output:
    highest: The highest fitness in the experiment
    avg: The average fitness in the experiment
    
    '''
    highest = 0
    total = 0
    for file in list_of_files:
        filepath = directory +"/"+file
        

        with open(filepath,'r') as f:
            lines = f.read().split("\n")
            fitness = float(lines[-1])
            if highest < fitness:
                highest = fitness
            total += fitness
        avg = total/len(list_of_files)

    return highest, avg

def get_params(directory):
    '''
    Input:
    directory: The path to folder that contains all of the experiment results.

    Output:
    data: Array containing all of the csv data
    '''
    # Gets the parameter txtfile containing param data
    filepath = directory +"/"+"params.txt"
    with open(filepath,'r') as f:
        line = f.read()
    data = line.split(',')
    return data

if __name__ == "__main__":
    #columns that will be used in the dataframe visualisation
    columns = ['iterations','pop_size','gene_count','pool_size','sim_iter','point_mutate_rate','point_mutate_amt','shrink_mutate_rate','grow_mutate_rate','highest','average']
    #init df
    df = pd.DataFrame(columns=columns)
    
    #change the target folder here
    folder = "newpop"
    
    for (root,dirs,files) in os.walk("results_archive/"+folder,topdown=True):
        #for every folder in the target path
        for dir in dirs:
            filepath = root + "/" + dir
            # print(root,dir)
            list_of_files = get_files(filepath)
            highest, avg = get_average_and_highest_fitness(filepath,list_of_files)

            #add param data and highest + avg as a row
            result_data = get_params(filepath)
            result_data.append(highest)
            result_data.append(avg)
            df.loc[len(df)] = result_data
            # print(filepath,result_data)
        
    
    #remove useless param thats didnt change
    df=df.drop('pool_size',axis = 1)
    #print to csv for graphs
    df.to_csv(folder+".csv")
    print(df)
