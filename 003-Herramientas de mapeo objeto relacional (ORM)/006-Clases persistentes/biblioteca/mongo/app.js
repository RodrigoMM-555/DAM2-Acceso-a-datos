// 1. Cargamos el driver de MongoDB
const { MongoClient } = require("mongodb");

const IP_VM = "127.0.0.1"; // <-- CAMBIA POR TU IP
const url = "mongodb://" + IP_VM + ":27018";
const cliente = new MongoClient(url);

async function main() {
  // 2. Nos conectamos al servidor a través de la red
  await cliente.connect();
  console.log("Conectado a MongoDB en " + IP_VM);

  // 3. Elegimos la base de datos y la colección
  const db = cliente.db("biblioteca");
  const libros = db.collection("libros");

  // 4. Vaciamos la colección para poder ejecutar el programa varias veces
  await libros.deleteMany({});

  // 5. CREATE: insertamos tres libros con campos distintos
  const res = await libros.insertMany([
    { titulo: "El Quijote", autor: "Cervantes", anio: 1605,
      generos: ["novela", "aventuras"] },
    { titulo: "La Regenta", autor: "Clarín", anio: 1884 },
    { titulo: "Nada", autor: "Carmen Laforet", anio: 1945, premio: "Nadal" }
  ]);
  console.log("Libros guardados: " + res.insertedCount);

  // 6. READ: buscamos los libros anteriores a 1900
  const antiguos = await libros.find({ anio: { $lt: 1900 } }).toArray();
  console.log("Libros anteriores a 1900:");
  for (const l of antiguos) {
    console.log("- " + l.titulo + " (" + l.anio + ") de " + l.autor);
  }

  // 7. UPDATE: corregimos el autor de La Regenta
  await libros.updateOne({ titulo: "La Regenta" },
    { $set: { autor: "Leopoldo Alas (Clarín)" } });
  console.log("Actualizado el autor de La Regenta");

  // 8. DELETE: borramos un libro
  await libros.deleteOne({ titulo: "Nada" });
  console.log("Borrado el libro Nada");

  const total = await libros.countDocuments();
  console.log("Quedan " + total + " libros en la colección");

  // 9. Cerramos la conexión
  await cliente.close();
}

main();
