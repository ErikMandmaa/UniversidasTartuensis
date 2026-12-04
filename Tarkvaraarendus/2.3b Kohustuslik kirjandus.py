fail = open("raamatud.txt", encoding="UTF-8") # Open the file with books

kirjandus_tabel = [] # Empty list to store books

for rida in fail:    # For each line in the file
    raamat = []     # Collect book title and page count into a list
    osad = rida.split(":") # Split the line at the colon

    pealkiri = osad[0].strip() # Extract the title
    leheküljed = int(osad[1]) # Extract the page count

    raamat.append(pealkiri) # Add the book title and page count to the list
    raamat.append(leheküljed) # Add the page count to the list

    kirjandus_tabel.append(raamat) # Add the book list to the literature table

fail.close() # Close the file

# Calculate and print books that take more than 4 days to read
print("Raamatud, mille lugemiseks kulub rohkem kui neli päeva:")

kogu_lehekülgi = 0 # Total pages for all books

for raamat in kirjandus_tabel: # For each book in the literature table
    pealkiri = raamat[0] # Book title
    leheküljed = raamat[1] # Page count