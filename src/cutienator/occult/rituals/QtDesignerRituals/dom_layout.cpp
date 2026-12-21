//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomLayout, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomLayout::DomLayout()
extern "C" Q_DECL_EXPORT
DomLayout *ritual_cute_dom_layout_new() {
  return new DomLayout();
}

//  DomLayout::~DomLayout()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_delete(DomLayout *self) {
  delete self;
}

//  void DomLayout::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_read(DomLayout *self, QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomLayout::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_write(
    const DomLayout *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomLayout::hasAttributeClass() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_layout_hasAttributeClass(const DomLayout *self) {
  return self->hasAttributeClass();
}

//  QString DomLayout::attributeClass() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_layout_attributeClass(const DomLayout *self) {
  return new QString(self->attributeClass());
}

//  void DomLayout::setAttributeClass(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_setAttributeClass(
    DomLayout *self,
    const QString *a) {
  self->setAttributeClass(*a);
}

//  void DomLayout::clearAttributeClass()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_clearAttributeClass(DomLayout *self) {
  self->clearAttributeClass();
}

//  bool DomLayout::hasAttributeName() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_layout_hasAttributeName(const DomLayout *self) {
  return self->hasAttributeName();
}

//  QString DomLayout::attributeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_layout_attributeName(const DomLayout *self) {
  return new QString(self->attributeName());
}

//  void DomLayout::setAttributeName(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_setAttributeName(
    DomLayout *self,
    const QString *a) {
  self->setAttributeName(*a);
}

//  void DomLayout::clearAttributeName()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_clearAttributeName(DomLayout *self) {
  self->clearAttributeName();
}

//  bool DomLayout::hasAttributeStretch() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_layout_hasAttributeStretch(const DomLayout *self) {
  return self->hasAttributeStretch();
}

//  QString DomLayout::attributeStretch() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_layout_attributeStretch(const DomLayout *self) {
  return new QString(self->attributeStretch());
}

//  void DomLayout::setAttributeStretch(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_setAttributeStretch(
    DomLayout *self,
    const QString *a) {
  self->setAttributeStretch(*a);
}

//  void DomLayout::clearAttributeStretch()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_clearAttributeStretch(DomLayout *self) {
  self->clearAttributeStretch();
}

//  bool DomLayout::hasAttributeRowStretch() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_layout_hasAttributeRowStretch(const DomLayout *self) {
  return self->hasAttributeRowStretch();
}

//  QString DomLayout::attributeRowStretch() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_layout_attributeRowStretch(const DomLayout *self) {
  return new QString(self->attributeRowStretch());
}

//  void DomLayout::setAttributeRowStretch(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_setAttributeRowStretch(
    DomLayout *self,
    const QString *a) {
  self->setAttributeRowStretch(*a);
}

//  void DomLayout::clearAttributeRowStretch()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_clearAttributeRowStretch(DomLayout *self) {
  self->clearAttributeRowStretch();
}

//  bool DomLayout::hasAttributeColumnStretch() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_layout_hasAttributeColumnStretch(
    const DomLayout *self) {
  return self->hasAttributeColumnStretch();
}

//  QString DomLayout::attributeColumnStretch() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_layout_attributeColumnStretch(
    const DomLayout *self) {
  return new QString(self->attributeColumnStretch());
}

//  void DomLayout::setAttributeColumnStretch(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_setAttributeColumnStretch(
    DomLayout *self,
    const QString *a) {
  self->setAttributeColumnStretch(*a);
}

//  void DomLayout::clearAttributeColumnStretch()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_clearAttributeColumnStretch(DomLayout *self) {
  self->clearAttributeColumnStretch();
}

//  bool DomLayout::hasAttributeRowMinimumHeight() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_layout_hasAttributeRowMinimumHeight(
    const DomLayout *self) {
  return self->hasAttributeRowMinimumHeight();
}

//  QString DomLayout::attributeRowMinimumHeight() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_layout_attributeRowMinimumHeight(
    const DomLayout *self) {
  return new QString(self->attributeRowMinimumHeight());
}

//  void DomLayout::setAttributeRowMinimumHeight(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_setAttributeRowMinimumHeight(
    DomLayout *self,
    const QString *a) {
  self->setAttributeRowMinimumHeight(*a);
}

//  void DomLayout::clearAttributeRowMinimumHeight()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_clearAttributeRowMinimumHeight(DomLayout *self) {
  self->clearAttributeRowMinimumHeight();
}

//  bool DomLayout::hasAttributeColumnMinimumWidth() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_layout_hasAttributeColumnMinimumWidth(
    const DomLayout *self) {
  return self->hasAttributeColumnMinimumWidth();
}

//  QString DomLayout::attributeColumnMinimumWidth() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_layout_attributeColumnMinimumWidth(
    const DomLayout *self) {
  return new QString(self->attributeColumnMinimumWidth());
}

//  void DomLayout::setAttributeColumnMinimumWidth(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_setAttributeColumnMinimumWidth(
    DomLayout *self,
    const QString *a) {
  self->setAttributeColumnMinimumWidth(*a);
}

//  void DomLayout::clearAttributeColumnMinimumWidth()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_clearAttributeColumnMinimumWidth(
    DomLayout *self) {
  self->clearAttributeColumnMinimumWidth();
}

//  QList<DomProperty *> DomLayout::elementProperty() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_layout_elementProperty_count(const DomLayout *self) {
  return int(self->elementProperty().size());
}

//  QList<DomProperty *> DomLayout::elementProperty() const: one of them
extern "C" Q_DECL_EXPORT
DomProperty *ritual_cute_dom_layout_elementProperty_at(
    const DomLayout *self,
    int place) {
  const QList<DomProperty *> list = self->elementProperty();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomLayout::setElementProperty(const QList<DomProperty *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_setElementProperty(
    DomLayout *self,
    DomProperty *const *items,
    int count) {
  QList<DomProperty *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementProperty(list);
}

//  QList<DomProperty *> DomLayout::elementAttribute() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_layout_elementAttribute_count(const DomLayout *self) {
  return int(self->elementAttribute().size());
}

//  QList<DomProperty *> DomLayout::elementAttribute() const: one of them
extern "C" Q_DECL_EXPORT
DomProperty *ritual_cute_dom_layout_elementAttribute_at(
    const DomLayout *self,
    int place) {
  const QList<DomProperty *> list = self->elementAttribute();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomLayout::setElementAttribute(const QList<DomProperty *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_setElementAttribute(
    DomLayout *self,
    DomProperty *const *items,
    int count) {
  QList<DomProperty *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementAttribute(list);
}

//  QList<DomLayoutItem *> DomLayout::elementItem() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_layout_elementItem_count(const DomLayout *self) {
  return int(self->elementItem().size());
}

//  QList<DomLayoutItem *> DomLayout::elementItem() const: one of them
extern "C" Q_DECL_EXPORT
DomLayoutItem *ritual_cute_dom_layout_elementItem_at(
    const DomLayout *self,
    int place) {
  const QList<DomLayoutItem *> list = self->elementItem();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomLayout::setElementItem(const QList<DomLayoutItem *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_layout_setElementItem(
    DomLayout *self,
    DomLayoutItem *const *items,
    int count) {
  QList<DomLayoutItem *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementItem(list);
}
