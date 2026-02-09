############################################################
# Interactive taxonomy sunburst for mitochondrial genomes
# Supplementary Interactive Figure S1
#
# Input:
#   - taxonomy_full_snapshot.csv
#
# Output:
#   - Supplementary_Interactive_Figure_S1_taxonomy_sunburst.html
#
# Description:
#   Creates an interactive Plotly sunburst
#   (Root → Phylum → Class → Order → Family)
#   with muted, NSD-friendly colors (ColorBrewer Set2).
############################################################

# -----------------------------
# Libraries
# -----------------------------
suppressPackageStartupMessages({
  library(dplyr)
  library(plotly)
  library(RColorBrewer)
  library(htmlwidgets)
})

# -----------------------------
# Load data
# -----------------------------
tax <- read.csv("taxonomy_full_snapshot.csv", stringsAsFactors = FALSE)

# Keep records with taxonomy needed for the plot
plot_data <- tax %>%
  filter(
    !is.na(Phylum),
    !is.na(Class),
    !is.na(Order),
    !is.na(Family)
  ) %>%
  count(Phylum, Class, Order, Family, name = "Count")

# -----------------------------
# Define a standard, muted palette by Phylum
# -----------------------------
phyla <- unique(plot_data$Phylum)
n_phy <- length(phyla)

# Use ColorBrewer Set2 and extend if needed
phylum_colors <- setNames(
  colorRampPalette(brewer.pal(8, "Set2"))(n_phy),
  phyla
)

# -----------------------------
# Build hierarchical data for sunburst
# Root → Phylum → Class → Order → Family
# -----------------------------
sunburst_data <- bind_rows(
  
  # Root node
  data.frame(
    ids = "All mitochondrial genomes",
    labels = "All mitochondrial genomes",
    parents = "",
    values = sum(plot_data$Count),
    colors = "#FFFFFF",
    stringsAsFactors = FALSE
  ),
  
  # Phylum level
  plot_data %>%
    group_by(Phylum) %>%
    summarise(Count = sum(Count), .groups = "drop") %>%
    transmute(
      ids = Phylum,
      labels = Phylum,
      parents = "All mitochondrial genomes",
      values = Count,
      colors = phylum_colors[Phylum]
    ),
  
  # Class level
  plot_data %>%
    group_by(Phylum, Class) %>%
    summarise(Count = sum(Count), .groups = "drop") %>%
    transmute(
      ids = paste(Phylum, Class, sep = "_"),
      labels = Class,
      parents = Phylum,
      values = Count,
      colors = phylum_colors[Phylum]
    ),
  
  # Order level
  plot_data %>%
    group_by(Phylum, Class, Order) %>%
    summarise(Count = sum(Count), .groups = "drop") %>%
    transmute(
      ids = paste(Phylum, Class, Order, sep = "_"),
      labels = Order,
      parents = paste(Phylum, Class, sep = "_"),
      values = Count,
      colors = phylum_colors[Phylum]
    ),
  
  # Family level
  plot_data %>%
    transmute(
      ids = paste(Phylum, Class, Order, Family, sep = "_"),
      labels = Family,
      parents = paste(Phylum, Class, Order, sep = "_"),
      values = Count,
      colors = phylum_colors[Phylum]
    )
)

# -----------------------------
# Create interactive sunburst
# -----------------------------
fig <- plot_ly(
  data = sunburst_data,
  ids = ~ids,
  labels = ~labels,
  parents = ~parents,
  values = ~values,
  type = "sunburst",
  branchvalues = "total",
  marker = list(colors = ~colors),
  hovertemplate = paste(
    "<b>%{label}</b><br>",
    "Genomes: %{value}<extra></extra>"
  )
)

fig <- fig %>% layout(
  title = list(
    text = "Taxonomic distribution of mitochondrial genomes",
    x = 0.5
  ),
  margin = list(l = 0, r = 0, b = 0, t = 60)
)

# -----------------------------
# Save interactive HTML (supplementary)
# -----------------------------
saveWidget(
  fig,
  file = "Supplementary_Interactive_Figure_S1_taxonomy_sunburst.html",
  selfcontained = TRUE
)

cat("Saved: Supplementary_Interactive_Figure_S1_taxonomy_sunburst.html\n")
