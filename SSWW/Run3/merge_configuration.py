
# tag: used to define root file name and more
tag = 'SSWW'
tagger = '261125_2230'
tag = tag + "_" + tagger

# File with dict of variables
variablesFile = "variables.py"

# File with dict of cuts
cutsFile = "cuts.py"

# file with list of samples
samplesFile = "samples.py"


# structure file for datacard
structureFile = "structure.py"

# nuisances file for mkDatacards and for mkShape
nuisancesFile = "nuisances.py"

outputDir = "./rootFile/"+tag

plotDir   = "./plots/"+tag


# Folders to merge
foldersToMerge = {

                  "2022" : {
                    "folder" : "../2022/configurations/261125_2230/",
                    "tag"    : "261125_2230",
                    #'tags': [('up', 'do')], ### used if the rootfiles come from a previous latinoRDF version, where the shared TAG_UP/TAG_DOWN were not already implemented
                  },

                  "2022EE" : {
                    "folder" : "../2022EE/configurations/261125_2230/",
                    "tag"    : "261125_2230",
                    #'tags': [('up', 'do')], ###
                  },

                  "2023" : {
                    "folder" : "../2023/configurations/261125_2230/",
                    "tag"    : "261125_2230",
                    #'tags': [('up', 'do')], ###
                  },

                  "2023BPix" : {
                    "folder" : "../2023BPix/configurations/261125_2230/",
                    "tag"    : "261125_2230",
                    #'tags': [('up', 'do')], ###
                  },

                  "2024" : {
                    "folder" : "../2024/configurations/261125_2230/",
                    "tag"    : "261125_2230",
                    #'tags': [('up', 'do')], ###
                   },

                  "2025" : {
                    'folder' : '../2025/configurations/261125_2230/',
                    'tag'    : '261125_2230',
                    #'tags': [('up', 'do')], ###
                  },

                  "2026" : {
                    'folder' : '../2026/configurations/261125_2230/',
                    'tag'    : '261125_2230',
                    #'tags': [('up', 'do')], ###
                  }
}



