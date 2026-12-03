use tiramemsu::*;

fn v(local: &str) -> Value { Value::iri(format!("urn:tiramemsu:v:{local}")) }
fn sys(local: &str) -> Value { Value::iri(format!("urn:tiramemsu:sys:{local}")) }

fn main() -> Result<()> {
    let db = Db::open("fix.db", OpenOptions::default())?;

    // tx 1: a route, a wrong distance, its source, and who wrote it
    let mut wrong = None;
    db.transact(TxOptions::default(), |tx| {
        let route = tx.assert(v("FRA"), v("route"), v("LHR"), Valid::ALWAYS)?.eid();
        let d = tx.assert(route, v("distanceKm"), Value::Int(665), Valid::ALWAYS)?.eid();
        tx.assert(d, v("source"), v("atlas"), Valid::ALWAYS)?;
        tx.meta(sys("author"), v("agent7"))?;        // a statement about the transaction
        wrong = Some(d);
        Ok(())
    })?;

    // tx 2: the correction, with a new source and a reason
    let fix = db.transact(TxOptions::default(), |tx| {
        let fixed = tx.supersede(wrong.unwrap(), Patch::object(Value::Int(655)))?;
        tx.assert(fixed, v("source"), v("airlineDB"), Valid::ALWAYS)?;
        tx.meta(sys("author"), v("agent9"))?;
        tx.meta(sys("reason"), Value::str("atlas typo"))?;
        Ok(())
    })?;

    let q = "SELECT ?d WHERE { v:FRA v:route v:LHR ~ ?r . ?r v:distanceKm ?d }";
    println!("{:?}", db.as_of(TimeRef::Tx(fix.t.0 - 1)).sparql(q)?);    // 665
    println!("{:?}", db.now().sparql(q)?);                               // 655
    db.now().cypher("MATCH (a)-[r:route]->(b) RETURN a, b, r.distanceKm",
                    &CypherParams::default())?;        // FRA, LHR, 655
    Ok(())
}
