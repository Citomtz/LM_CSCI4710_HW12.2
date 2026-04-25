from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD

#number of doors
n = 70
doors = list(range(n))

# Defining the network structure
model = DiscreteBayesianNetwork([("C", "H"), ("P", "H")])

# Defining the CPDs:
cpd_c = TabularCPD("C", n, [[1/n] for _ in doors])
cpd_p = TabularCPD("P", n, [[1/n] for _ in doors])

#make some empty rows to hold the final answer in a structured way
rows = [[] for _ in doors] #one row per host door value
for c in doors:
    for p in doors:
        for h in doors:
            if c != p:
                if h ==p:
                    prob =1.0
                else:
                    prob = 0.0
            else:
                if h != c:
                    prob = 1/(n-1)
                else:
                    prob = 0.0
            rows[h].append(prob)
print(rows)

cpd_h = TabularCPD(
    "H",
    n,
    rows,
    evidence=["C", "P"],
    evidence_card=[n,n])

# Associating the CPDs with the network structure.
model.add_cpds(cpd_c, cpd_p, cpd_h)

# Some other methods
print(model.get_cpds())

# check_model check for the model structure and the associated CPD and returns True if everything is correct otherwise throws an exception
model.check_model()
# Infering the posterior probability
from pgmpy.inference import VariableElimination

infer = VariableElimination(model)
posterior_p = infer.query(["P"], evidence={"C": 25, "H": 18})
print(posterior_p)