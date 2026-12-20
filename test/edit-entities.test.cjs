const test = require("node:test");
const assert = require("node:assert/strict");
const Core = require("../core.js");
test("student and book edits retain existing reading relations", () => {
  let state = Core.addStudent(Core.blank(), "Ada", "s1");
  state = Core.addBook(state, "Kitap", "Yazar", "b1");
  state = Core.addReading(state, {id:"r1", studentId:"s1", bookId:"b1", date:"2026-12-20", pages:20, minutes:25});
  const updated = Core.updateBook(Core.updateStudent(state,"s1","Ada Yeni"),"b1","Yeni Kitap","Yeni Yazar");
  assert.equal(updated.students[0].name,"Ada Yeni");
  assert.equal(updated.books[0].title,"Yeni Kitap");
  assert.deepEqual(updated.readings, state.readings);
  assert.equal(Core.analysis(updated,"s1").pages,20);
  assert.throws(() => Core.updateStudent(updated,"s1","   "));
  assert.throws(() => Core.updateBook(updated,"missing","Kitap",""));
  assert.equal(state.books[0].title,"Kitap");
});
