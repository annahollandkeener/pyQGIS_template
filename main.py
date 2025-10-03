#imports
from qgis.core import QgsApplication

#Supply path to qgis install location
QgsApplication.setPrefixPath(QgsApplication.prefixPath(), True)

# Create a reference to the QgsApplication.  Setting the
# second argument to False disables the GUI.
qgs = QgsApplication([], False)

#Load providers
qgs.initQgis()

#Importing all native functions
import nativeFunctions

#------------USER INPUTS--------------------

#DEFINE YOUR INPUTS HERE:

exampleInput = "Yippee!"

#-------------CALL FUNCTIONS HERE---------------------

nativeFunctions.exampleFunction(exampleInput)

#-----------------------------------------------------

# Finally, exitQgis() is called to remove the
# provider and layer registries from memory

print("\nDONE! :)\n")

qgs.exitQgis()




