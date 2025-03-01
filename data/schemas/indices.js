// Record all the indices we want on various collections in a format executable
// by mongosh.

use apiDB 
db.APIs.createIndex({API_ID: 1}, {unique: 1})
db.categories.createIndex({cat_code: 1}, {unique: 1})
db.factors.createIndex({code: 1}, {unique: 1})

use geoDB
db.USStates.createIndex({code: 1}, {unique: 1})
db.UNCountries.createIndex({three_char_code: 1}, {unique: 1})
db.UNCountries.createIndex({two_char_code: 1}, {unique: 1})
db.CanProvinces.createIndex({code: 1}, {unique: 1})
db.CanRegions.createIndex({code: 1}, {unique: 1})

use journalDB
db.SFA_texts.createIndex({title: 1}, {unique: 1})

use userDB
db.users.createIndex({email: 1}, {unique: 1})

use sfaDB
db.crt_indices.createIndex({date: 1, index: 1}, {unique: true})

use userDB
db.security_protocols.createIndex({protocol_name:1},{unique:true})

use hmdaDB
db.AK.createIndex({activity_year: 1})
db.AL.createIndex({activity_year: 1})
db.AR.createIndex({activity_year: 1})
db.AZ.createIndex({activity_year: 1})
db.CA.createIndex({activity_year: 1})
db.CO.createIndex({activity_year: 1})
db.CT.createIndex({activity_year: 1})
db.DC.createIndex({activity_year: 1})
db.DE.createIndex({activity_year: 1})
db.FL.createIndex({activity_year: 1})
db.GA.createIndex({activity_year: 1})
db.HI.createIndex({activity_year: 1})
db.IA.createIndex({activity_year: 1})
db.ID.createIndex({activity_year: 1})
db.IL.createIndex({activity_year: 1})
db.IN.createIndex({activity_year: 1})
db.KS.createIndex({activity_year: 1})
db.LA.createIndex({activity_year: 1})
db.MA.createIndex({activity_year: 1})
db.MD.createIndex({activity_year: 1})
db.ME.createIndex({activity_year: 1})
db.MI.createIndex({activity_year: 1})
db.MN.createIndex({activity_year: 1})
db.MO.createIndex({activity_year: 1})
db.MS.createIndex({activity_year: 1})
db.MT.createIndex({activity_year: 1})
db.NC.createIndex({activity_year: 1})
db.ND.createIndex({activity_year: 1})
db.NE.createIndex({activity_year: 1})
db.NH.createIndex({activity_year: 1})
db.NJ.createIndex({activity_year: 1})
db.NM.createIndex({activity_year: 1})
db.NV.createIndex({activity_year: 1})
db.NY.createIndex({activity_year: 1})
db.OH.createIndex({activity_year: 1})
db.OK.createIndex({activity_year: 1})
db.OR.createIndex({activity_year: 1})
db.PA.createIndex({activity_year: 1})
db.RI.createIndex({activity_year: 1})
db.SC.createIndex({activity_year: 1})
db.SD.createIndex({activity_year: 1})
db.TN.createIndex({activity_year: 1})
db.TX.createIndex({activity_year: 1})
db.UT.createIndex({activity_year: 1})
db.VA.createIndex({activity_year: 1})
db.VT.createIndex({activity_year: 1})
db.WA.createIndex({activity_year: 1})
db.WI.createIndex({activity_year: 1})
db.WV.createIndex({activity_year: 1})
db.WY.createIndex({activity_year: 1})
