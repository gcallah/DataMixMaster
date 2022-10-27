db.APIs.updateMany(
  {},
  [{
    $set: {
      "cols": {
        $map: {
          input: "$cols",
          in: {
            $mergeObjects: [
              "$$this",
              {
                Items: {
                  $map: {
                    input: "$$this.Items",
                    in: {
                      domain: "$$this.domain_type",
                      rename: "$$this.rename"
                      drop: "$$this.drop"
                    }
                  }
                }
              }
            ]
          }
        }
      }
    }
  }]
)
