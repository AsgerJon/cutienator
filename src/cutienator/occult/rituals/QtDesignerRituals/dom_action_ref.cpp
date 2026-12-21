//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomActionRef, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomActionRef::DomActionRef()
extern "C" Q_DECL_EXPORT
DomActionRef *ritual_cute_dom_action_ref_new() {
  return new DomActionRef();
}

//  DomActionRef::~DomActionRef()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_action_ref_delete(DomActionRef *self) {
  delete self;
}

//  void DomActionRef::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_action_ref_read(
    DomActionRef *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomActionRef::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_action_ref_write(
    const DomActionRef *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomActionRef::hasAttributeName() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_action_ref_hasAttributeName(const DomActionRef *self) {
  return self->hasAttributeName();
}

//  QString DomActionRef::attributeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_action_ref_attributeName(const DomActionRef *self) {
  return new QString(self->attributeName());
}

//  void DomActionRef::setAttributeName(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_action_ref_setAttributeName(
    DomActionRef *self,
    const QString *a) {
  self->setAttributeName(*a);
}

//  void DomActionRef::clearAttributeName()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_action_ref_clearAttributeName(DomActionRef *self) {
  self->clearAttributeName();
}
