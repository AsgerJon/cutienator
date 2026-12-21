//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomColumn, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomColumn::DomColumn()
extern "C" Q_DECL_EXPORT
DomColumn *ritual_cute_dom_column_new() {
  return new DomColumn();
}

//  DomColumn::~DomColumn()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_column_delete(DomColumn *self) {
  delete self;
}

//  void DomColumn::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_column_read(DomColumn *self, QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomColumn::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_column_write(
    const DomColumn *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QList<DomProperty *> DomColumn::elementProperty() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_column_elementProperty_count(const DomColumn *self) {
  return int(self->elementProperty().size());
}

//  QList<DomProperty *> DomColumn::elementProperty() const: one of them
extern "C" Q_DECL_EXPORT
DomProperty *ritual_cute_dom_column_elementProperty_at(
    const DomColumn *self,
    int place) {
  const QList<DomProperty *> list = self->elementProperty();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomColumn::setElementProperty(const QList<DomProperty *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_column_setElementProperty(
    DomColumn *self,
    DomProperty *const *items,
    int count) {
  QList<DomProperty *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementProperty(list);
}
