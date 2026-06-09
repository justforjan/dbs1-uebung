ALTER TABLE tmovies ADD PRIMARY KEY (tconst);

ALTER TABLE nbasics ADD PRIMARY KEY (nconst);

ALTER TABLE tprincipals
ADD FOREIGN KEY (tconst)
REFERENCES tmovies (tconst);

ALTER TABLE tprincipals
ADD FOREIGN KEY (nconst)
REFERENCES nbasics (nconst);

CREATE UNIQUE INDEX ON tmovies (tconst);
CREATE UNIQUE INDEX ON nbasics (nconst);