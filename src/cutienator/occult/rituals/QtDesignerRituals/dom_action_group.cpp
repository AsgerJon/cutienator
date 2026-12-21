//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomActionGroup, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomActionGroup::DomActionGroup()
extern "C" Q_DECL_EXPORT
DomActionGroup *ritual_cute_dom_action_group_new() {
  return new DomActionGroup();
}

//  DomActionGroup::~DomActionGroup()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_action_group_delete(DomActionGroup *self) {
  delete self;
}

//  void DomActionGroup::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_action_group_read(
    DomActionGroup *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomActionGroup::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_action_group_write(
    const DomActionGroup *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomActionGroup::hasAttributeName() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_action_group_hasAttributeName(
    const DomActionGroup *self) {
  return self->hasAttributeName();
}

//  QString DomActionGroup::attributeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_action_group_attributeName(
    const DomActionGroup *self) {
  return new QString(self->attributeName());
}

//  void DomActionGroup::setAttributeName(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_action_group_setAttributeName(
    DomActionGroup *self,
    const QString *a) {
  self->setAttributeName(*a);
}

//  void DomActionGroup::clearAttributeName()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_action_group_clearAttributeName(DomActionGroup *self) {
  self->clearAttributeName();
}

//  QList<DomAction *> DomActionGroup::elementAction() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_action_group_elementAction_count(
    const DomActionGroup *self) {
  return int(self->elementAction().size());
}

//  QList<DomAction *> DomActionGroup::elementAction() const: one of them
extern "C" Q_DECL_EXPORT
DomAction *ritual_cute_dom_action_group_elementAction_at(
    const DomActionGroup *self,
    int place) {
  const QList<DomAction *> list = self->elementAction();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomActionGroup::setElementAction(const QList<DomAction *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_action_group_setElementAction(
    DomActionGroup *self,
    DomAction *const *items,
    int count) {
  QList<DomAction *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementAction(list);
}

//  QList<DomActionGroup *> DomActionGroup::elementActionGroup() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_action_group_elementActionGroup_count(
    const DomActionGroup *self) {
  return int(self->elementActionGroup().size());
}

//  QList<DomActionGroup *> DomActionGroup::elementActionGroup() const: one of them
extern "C" Q_DECL_EXPORT
DomActionGroup *ritual_cute_dom_action_group_elementActionGroup_at(
    const DomActionGroup *self,
    int place) {
  const QList<DomActionGroup *> list = self->elementActionGroup();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomActionGroup::setElementActionGroup(const QList<DomActionGroup *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_action_group_setElementActionGroup(
    DomActionGroup *self,
    DomActionGroup *const *items,
    int count) {
  QList<DomActionGroup *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementActionGroup(list);
}

//  QList<DomProperty *> DomActionGroup::elementProperty() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_action_group_elementProperty_count(
    const DomActionGroup *self) {
  return int(self->elementProperty().size());
}

//  QList<DomProperty *> DomActionGroup::elementProperty() const: one of them
extern "C" Q_DECL_EXPORT
DomProperty *ritual_cute_dom_action_group_elementProperty_at(
    const DomActionGroup *self,
    int place) {
  const QList<DomProperty *> list = self->elementProperty();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomActionGroup::setElementProperty(const QList<DomProperty *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_action_group_setElementProperty(
    DomActionGroup *self,
    DomProperty *const *items,
    int count) {
  QList<DomProperty *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementProperty(list);
}

//  QList<DomProperty *> DomActionGroup::elementAttribute() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_action_group_elementAttribute_count(
    const DomActionGroup *self) {
  return int(self->elementAttribute().size());
}

//  QList<DomProperty *> DomActionGroup::elementAttribute() const: one of them
extern "C" Q_DECL_EXPORT
DomProperty *ritual_cute_dom_action_group_elementAttribute_at(
    const DomActionGroup *self,
    int place) {
  const QList<DomProperty *> list = self->elementAttribute();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomActionGroup::setElementAttribute(const QList<DomProperty *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_action_group_setElementAttribute(
    DomActionGroup *self,
    DomProperty *const *items,
    int count) {
  QList<DomProperty *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementAttribute(list);
}
