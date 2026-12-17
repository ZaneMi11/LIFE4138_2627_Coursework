import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns #All potential python libraries required and loaded

file1 = "A_vs_B.deseq2.results.tsv" #The datasets being imported
file2 = "A_vs_F.deseq2.results.tsv"

data1 = pd.read_csv(file1, sep="\t") #\t needed as the data is in .tsv files
data2 = pd.read_csv(file2, sep="\t")

print(data1.head())
print(data2.head())
print(data1.shape) #Needed to be added after not just head
print(data2.shape)

print(data1.isna().sum()) #Same as the R script this will check for missing values
print(data2.isna().sum())

#print(data1["gene_id"].sum())
#print(data2["gene_id"].sum())
print(data1["gene_id"].duplicated().sum())
print(data2["gene_id"].duplicated().sum())

p_threshold = 0.05 #Statistically significant p value
fc_threshold = 1
#significant1 = data1[data1] < p_threshold]
#significant2 = data2[data2] < p_threshold]
significant1 = data1[data1["padj"] < p_threshold] #padj needed to adjust p value 
significant2 = data2[data2["padj"] < p_threshold]
# A vs B
up1 = significant1[significant1["log2FoldChange"] >= fc_threshold] #This this Selects genes with at least halved expression
down1 = significant1[significant1["log2FoldChange"] <= -fc_threshold] #This selects genes with at least doubled expression

print("A vs B")
print("Upregulated:", len(up1))
print("Downregulated:", len(down1))
# A vs F - Legit the same just with the second significant
up2 = significant2[significant2["log2FoldChange"] >= fc_threshold] #This this Selects genes with at least halved expression
down2 = significant2[significant2["log2FoldChange"] <= -fc_threshold] #This selects genes with at least doubled expression

print("A vs F")
print("Upregulated:", len(up2)) #Didnt change up1 to up2 meaning it was  not a defined variable and so caused an error when ran  
print("Downregulated:", len(down2))
# Summary statistics for A vs B
print("A vs B summary statistics")
print(data1["pvalue"].describe())
print(data1["log2FoldChange"].describe())
# Summary statistics for A vs F
print("A vs F summary statistics")
print(data2["pvalue"].describe())
print(data2["log2FoldChange"].describe())
# Volcano plot for A vs B
plt.figure()

plt.scatter(data1["log2FoldChange"],
            #-np.log1(data1["padj"]), #Log1 causes it to crash and nothing runs 
	    -np.log10(data1["padj"]),
            color="grey", alpha=0.4)

plt.scatter(up1["log2FoldChange"],
            #-np.log1(up1["padj"]),
            -np.log10(up1["padj"]),
            color="red", label="Upregulated")

plt.scatter(down1["log2FoldChange"],
            #-np.log1(down1["padj"]),
	    -np.log10(down1["padj"]),
            color="blue", label="Downregulated")

plt.xlabel("Log2 fold change")
#plt.ylabel("-Log1 adjusted p-value")
plt.ylabel("-Log10 adjusted p-value")
plt.title("Volcano plot: A vs B")
plt.legend()

plt.savefig("volcano_AB.png")
plt.close()
# Volcano plot for A vs F - same as above again
plt.figure()
#Only changed half from 1 to 2 so got runtime error
plt.scatter(data2["log2FoldChange"],
            -np.log10(data2["padj"]),
           #color="white", alpha=0.4) - Turns out making something white on a white background is a terrible idea
            color="black", alpha=0.4)

plt.scatter(up2["log2FoldChange"],
            -np.log10(up2["padj"]),
            color="purple", label="Upregulated")

plt.scatter(down2["log2FoldChange"],
            -np.log10(down2["padj"]),
            color="orange", label="Downregulated")

plt.xlabel("Log2 fold change")
plt.ylabel("-Log10 adjusted p-value")
plt.title("Volcano plot: A vs F")
plt.legend()

plt.savefig("volcano_AF.png")
plt.close()
# MA plot for A vs B
plt.figure()

plt.scatter(data1["baseMean"],
            data1["log2FoldChange"],
            #color="grey", alpha=0.4) - changed colour to make the graph look nicer
            color="red", alpha=0.4)

plt.xscale("log")
#plt.axhline(y=2, color="black") - messed around with it to see what it actually does
plt.axhline(y=0, color="black")


plt.xlabel("Mean normalised")
plt.ylabel("Log2 fold change")
plt.title("MA plot: A vs B")

plt.savefig("MA_AB.png")
plt.close()

# MA plot for A vs F
plt.figure()

plt.scatter(data2["baseMean"],
            data2["log2FoldChange"],
            #color="grey", alpha=0.4)
            color="blue", alpha=0.4)

plt.xscale("log")
plt.axhline(y=0, color="black")

plt.xlabel("Mean normalised")
plt.ylabel("Log2 fold change")
plt.title("MA plot: A vs F")

plt.savefig("MA_AF.png")
plt.close()
#histogram for A vs B
plt.figure()

plt.hist(data1["pvalue"].dropna(),
         bins=30, color="red")

plt.xlabel("P-value")
plt.ylabel("Frequency")
plt.title("P-value distribution: A vs B")

plt.savefig("histogram_AB.png")
plt.close()

#histogram for A vs F
plt.figure()

plt.hist(data2["pvalue"].dropna(),
         bins=30, color="blue")

plt.xlabel("P-value")
plt.ylabel("Frequency")
plt.title("P-value distribution: A vs F")

plt.savefig("histogram_AF.png")
plt.close()
# Select the top 20
#top_genes = significant.sort("padj").head(20)
#top_genes = significant2.sort("padj").head(20)
top_genes = significant2.sort_values("padj").head(20)

heatmap1 = data1.set_index("gene_id") #Had to run them next to each other not seperatley like the other graphs as this is to fix data
heatmap2 = data2.set_index("gene_id")

gene_ids = top_genes["gene_id"]

heatmap_data = pd.DataFrame()

#heatmap_data["A vs B"] = heatmap1["log2FoldChange"].(gene_ids)
#heatmap_data["A vs F"] = heatmap2["log2FoldChange"].(gene_ids)
heatmap_data["A vs B"] = heatmap1["log2FoldChange"].reindex(gene_ids) #Needed raindex so it actually runs but also because it matches the same genes in both datasets, this is the other reasons running them seperatley doesn't work need the data together 
heatmap_data["A vs F"] = heatmap2["log2FoldChange"].reindex(gene_ids)
# Heatmap
plt.figure(figsize=(5, 8))

sns.heatmap(heatmap_data, cmap="coolwarm", center=0)

plt.title("Top 20 differentially expressed genes")
plt.ylabel("Gene ID")
plt.tight_layout()

plt.savefig("heatmap.png") #It's super ugly but we're just gonna deal with it :)
plt.close()
# Export gene lists
#up1.to_csv("AB_upregulated.csv", index=FALSE) - Remember it's case sensetive also indentation sensetive but most of those have now been fixed 
#down1.to_csv("AB_downregulated.csv", index=FALSE)
up1.to_csv("AB_upregulated.csv", index=False)
down1.to_csv("AB_downregulated.csv", index=False)

up2.to_csv("AF_upregulated.csv", index=False)
down2.to_csv("AF_downregulated.csv", index=False)
