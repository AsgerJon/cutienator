//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomRow, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomRow::DomRow()
extern "C" Q_DECL_EXPORT
DomRow *ritual_cute_dom_row_new() {
  return new DomRow();
}

//  DomRow::~DomRow()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_row_delete(DomRow *self) {
  delete self;
}

//  void DomRow::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_row_read(DomRow *self, QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomRow::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_row_write(
    const DomRow *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QList<DomProperty *> DomRow::elementProperty() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_row_elementProperty_count(const DomRow *self) {
  return int(self->elementProperty().size());
}

//  QList<DomProperty *> DomRow::elementProperty() const: one of them
extern "C" Q_DECL_EXPORT
DomProperty *ritual_cute_dom_row_elementProperty_at(
    const DomRow *self,
    int place) {
  const QList<DomProperty *> list = self->elementProperty();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomRow::setElementProperty(const QList<DomProperty *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_row_setElementProperty(
    DomRow *self,
    DomProperty *const *items,
    int count) {
  QList<DomProperty *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementProperty(list);
}
