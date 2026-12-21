//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomAction, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomAction::DomAction()
extern "C" Q_DECL_EXPORT
DomAction *ritual_cute_dom_action_new() {
  return new DomAction();
}

//  DomAction::~DomAction()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_action_delete(DomAction *self) {
  delete self;
}

//  void DomAction::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_action_read(DomAction *self, QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomAction::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_action_write(
    const DomAction *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomAction::hasAttributeName() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_action_hasAttributeName(const DomAction *self) {
  return self->hasAttributeName();
}

//  QString DomAction::attributeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_action_attributeName(const DomAction *self) {
  return new QString(self->attributeName());
}

//  void DomAction::setAttributeName(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_action_setAttributeName(
    DomAction *self,
    const QString *a) {
  self->setAttributeName(*a);
}

//  void DomAction::clearAttributeName()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_action_clearAttributeName(DomAction *self) {
  self->clearAttributeName();
}

//  bool DomAction::hasAttributeMenu() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_action_hasAttributeMenu(const DomAction *self) {
  return self->hasAttributeMenu();
}

//  QString DomAction::attributeMenu() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_action_attributeMenu(const DomAction *self) {
  return new QString(self->attributeMenu());
}

//  void DomAction::setAttributeMenu(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_action_setAttributeMenu(
    DomAction *self,
    const QString *a) {
  self->setAttributeMenu(*a);
}

//  void DomAction::clearAttributeMenu()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_action_clearAttributeMenu(DomAction *self) {
  self->clearAttributeMenu();
}

//  QList<DomProperty *> DomAction::elementProperty() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_action_elementProperty_count(const DomAction *self) {
  return int(self->elementProperty().size());
}

//  QList<DomProperty *> DomAction::elementProperty() const: one of them
extern "C" Q_DECL_EXPORT
DomProperty *ritual_cute_dom_action_elementProperty_at(
    const DomAction *self,
    int place) {
  const QList<DomProperty *> list = self->elementProperty();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomAction::setElementProperty(const QList<DomProperty *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_action_setElementProperty(
    DomAction *self,
    DomProperty *const *items,
    int count) {
  QList<DomProperty *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementProperty(list);
}

//  QList<DomProperty *> DomAction::elementAttribute() const: how many
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_action_elementAttribute_count(const DomAction *self) {
  return int(self->elementAttribute().size());
}

//  QList<DomProperty *> DomAction::elementAttribute() const: one of them
extern "C" Q_DECL_EXPORT
DomProperty *ritual_cute_dom_action_elementAttribute_at(
    const DomAction *self,
    int place) {
  const QList<DomProperty *> list = self->elementAttribute();
  if (place < 0 || place >= list.size()) return nullptr;
  return list.at(place);
}

//  void DomAction::setElementAttribute(const QList<DomProperty *> &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_action_setElementAttribute(
    DomAction *self,
    DomProperty *const *items,
    int count) {
  QList<DomProperty *> list;
  list.reserve(count);
  for (int place = 0; place < count; ++place)
    list.append(items[place]);
  self->setElementAttribute(list);
}
