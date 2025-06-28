# If you on a Windows machine with any Python version 
# or an M1 mac with any Python version
# or an Intel Mac with Python > 3.7
# this multi-threaded version does not work
# please use test_ga_single_thread.py on those setups
import sys
import unittest
import population
import simulation 
import genome 
import creature 
import numpy as np


def testBasicGA():

    #declared here for ease
    iterations = 300
    pop_size = 10
    gene_count = 3
    pool_size = 10
    sim_iter = 2400
    point_mutate_rate = 0.1 # 0.1
    point_mutate_amt = 0.25 # 0.25
    shrink_mutate_rate = 0.25 #0.25
    grow_mutate_rate = 0.1 #0.1

    #create a string for the parameters file writing
    meta = str(iterations)+","+str(pop_size)+","+str(gene_count)+","+str(pool_size)+","+str(sim_iter)+","
    meta += str(point_mutate_rate)+","+str(point_mutate_amt)+","+str(shrink_mutate_rate)+","+str(grow_mutate_rate)

    pop = population.Population(pop_size=pop_size, 
                                gene_count=gene_count)
    sim = simulation.ThreadedSim(pool_size=pool_size)
    
    #write params into txtfile
    with open("elite/params.txt","w") as f:
        f.write(meta)

    for iteration in range(iterations):
        sim.eval_population(pop, sim_iter)
        # for cr in pop.creatures:
        #     sim.run_creature(cr, sim_iter)  
        fits = [cr.get_distance_travelled() 
                for cr in pop.creatures]
        links = [len(cr.get_expanded_links()) 
                for cr in pop.creatures]
        print(iteration, "fittest:", np.round(np.max(fits), 3), 
                "mean:", np.round(np.mean(fits), 3), "mean links", np.round(np.mean(links)), "max links", np.round(np.max(links)))       
        # fit_map = population.Population.get_fitness_map(fits)
        fit_map = population.Population.get_probability_map(fits)
        new_creatures = []
        for i in range(len(pop.creatures)):

            ##original code commented out to test functions
            # p1_ind = population.Population.select_parent(fit_map)
            # p2_ind = population.Population.select_parent(fit_map)
            p1_ind = population.Population.roulette_selection(fit_map)
            p2_ind = population.Population.roulette_selection(fit_map)
            p1 = pop.creatures[p1_ind]
            p2 = pop.creatures[p2_ind]

            # now we have the parents!
            dna = genome.Genome.crossover(p1.dna, p2.dna)
            dna = genome.Genome.point_mutate(dna, rate=point_mutate_rate, amount=point_mutate_amt)
            dna = genome.Genome.shrink_mutate(dna, rate=shrink_mutate_rate)
            dna = genome.Genome.grow_mutate(dna, rate=grow_mutate_rate)
            cr = creature.Creature(1)
            cr.update_dna(dna)
            new_creatures.append(cr)
        # elitism
        max_fit = np.max(fits)

        for cr in pop.creatures:
            if cr.get_distance_travelled() == max_fit:
                new_cr = creature.Creature(1)
                new_cr.update_dna(cr.dna)
                new_creatures[0] = new_cr

                ## write to csv every 10 iterations
                if (iteration+1) % 10 == 0 or iteration+1 == iterations or iteration == 0:
                    filename = "elite/elite_"+str(iteration+1)+".csv"
                    # print(cr.last_position)
                    genome.Genome.to_csv(cr.dna, filename,max_fit)
                break
        
        pop.creatures = new_creatures

if __name__ == "__main__":
    testBasicGA()