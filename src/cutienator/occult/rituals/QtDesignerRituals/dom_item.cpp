//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomItem, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomItem::DomItem()
extern "C" Q_DECL_EXPORT
DomItem *ritual_cute_dom_item_new() {
  return new DomItem();
}

//  DomItem::~DomItem()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_item_delete(DomItem *self) {
  delete self;
}

//  void DomItem::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_item_read(DomItem *self, QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomItem::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_item_write(
    const DomItem *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomItem::hasAttributeRow() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_item_hasAttributeRow(const DomItem *self) {
  return self->hasAttributeRow();
}

//  int DomItem::attributeRow() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_item_attributeRow(const DomItem *self) {
  return self->attributeRow();
}

//  void DomItem::setAttributeRow(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_item_setAttributeRow(DomItem *self, int a) {
  self->setAttributeRow(a);
}

//  void DomItem::clearAttributeRow()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_item_clearAttributeRow(DomItem *self) {
  self->clearAttributeRow();
}

//  bool DomItem::hasAttributeColumn() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_item_hasAttributeColumn(const DomItem *self) {
  return self->hasAttributeColumn();
}

//  int DomItem::attributeColumn() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_item_attributeColumn(const DomItem *self) {
  return self->attributeColumn();
}

//  void DomItem::setAttributeColumn(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_item_setAttributeColumn(DomItem *self, int a) {
  self->setAttributeColumn(a);
}

//  void DomItem::clearAttributeColumn()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_item_clearAttributeColumn(DomItem *self) {
  self->clearAttributeColumn();
}

//  QList<DomProperty *> DomItem::elementProperty() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_item_elementProperty_count(const DomItem *self) {
  return int(self->elementProperty().size());
}

//  QList<DomProperty *> DomItem::elementProperty() const: one of them
extern "C" Q_DECL_EXPORT
DomProperty *ritual_cute_dom_item_elementProperty_at(
    const DomItem *self,
    int place) {
  const QList<DomProperty *> list = self->elementProperty();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomItem::setElementProperty(const QList<DomProperty *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_item_setElementProperty(
    DomItem *self,
    DomProperty *const *items,
    int count) {
  QList<DomProperty *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementProperty(list);
}

//  QList<DomItem *> DomItem::elementItem() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_item_elementItem_count(const DomItem *self) {
  return int(self->elementItem().size());
}

//  QList<DomItem *> DomItem::elementItem() const: one of them
extern "C" Q_DECL_EXPORT
DomItem *ritual_cute_dom_item_elementItem_at(
    const DomItem *self,
    int place) {
  const QList<DomItem *> list = self->elementItem();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomItem::setElementItem(const QList<DomItem *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_item_setElementItem(
    DomItem *self,
    DomItem *const *items,
    int count) {
  QList<DomItem *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementItem(list);
}
