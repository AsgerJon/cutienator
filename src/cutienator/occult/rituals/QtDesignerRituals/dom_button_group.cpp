//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomButtonGroup, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomButtonGroup::DomButtonGroup()
extern "C" Q_DECL_EXPORT
DomButtonGroup *ritual_cute_dom_button_group_new() {
  return new DomButtonGroup();
}

//  DomButtonGroup::~DomButtonGroup()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_button_group_delete(DomButtonGroup *self) {
  delete self;
}

//  void DomButtonGroup::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_button_group_read(
    DomButtonGroup *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomButtonGroup::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_button_group_write(
    const DomButtonGroup *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomButtonGroup::hasAttributeName() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_button_group_hasAttributeName(
    const DomButtonGroup *self) {
  return self->hasAttributeName();
}

//  QString DomButtonGroup::attributeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_button_group_attributeName(
    const DomButtonGroup *self) {
  return new QString(self->attributeName());
}

//  void DomButtonGroup::setAttributeName(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_button_group_setAttributeName(
    DomButtonGroup *self,
    const QString *a) {
  self->setAttributeName(*a);
}

//  void DomButtonGroup::clearAttributeName()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_button_group_clearAttributeName(DomButtonGroup *self) {
  self->clearAttributeName();
}

//  QList<DomProperty *> DomButtonGroup::elementProperty() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_button_group_elementProperty_count(
    const DomButtonGroup *self) {
  return int(self->elementProperty().size());
}

//  QList<DomProperty *> DomButtonGroup::elementProperty() const: one of them
extern "C" Q_DECL_EXPORT
DomProperty *ritual_cute_dom_button_group_elementProperty_at(
    const DomButtonGroup *self,
    int place) {
  const QList<DomProperty *> list = self->elementProperty();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomButtonGroup::setElementProperty(const QList<DomProperty *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_button_group_setElementProperty(
    DomButtonGroup *self,
    DomProperty *const *items,
    int count) {
  QList<DomProperty *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementProperty(list);
}

//  QList<DomProperty *> DomButtonGroup::elementAttribute() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_button_group_elementAttribute_count(
    const DomButtonGroup *self) {
  return int(self->elementAttribute().size());
}

//  QList<DomProperty *> DomButtonGroup::elementAttribute() const: one of them
extern "C" Q_DECL_EXPORT
DomProperty *ritual_cute_dom_button_group_elementAttribute_at(
    const DomButtonGroup *self,
    int place) {
  const QList<DomProperty *> list = self->elementAttribute();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomButtonGroup::setElementAttribute(const QList<DomProperty *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_button_group_setElementAttribute(
    DomButtonGroup *self,
    DomProperty *const *items,
    int count) {
  QList<DomProperty *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementAttribute(list);
}
