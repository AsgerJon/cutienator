//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomSizePolicy, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomSizePolicy::DomSizePolicy()
extern "C" Q_DECL_EXPORT
DomSizePolicy *ritual_cute_dom_size_policy_new() {
  return new DomSizePolicy();
}

//  DomSizePolicy::~DomSizePolicy()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_size_policy_delete(DomSizePolicy *self) {
  delete self;
}

//  void DomSizePolicy::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_size_policy_read(
    DomSizePolicy *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomSizePolicy::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_size_policy_write(
    const DomSizePolicy *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomSizePolicy::hasAttributeHSizeType() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_size_policy_hasAttributeHSizeType(
    const DomSizePolicy *self) {
  return self->hasAttributeHSizeType();
}

//  QString DomSizePolicy::attributeHSizeType() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_size_policy_attributeHSizeType(
    const DomSizePolicy *self) {
  return new QString(self->attributeHSizeType());
}

//  void DomSizePolicy::setAttributeHSizeType(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_size_policy_setAttributeHSizeType(
    DomSizePolicy *self,
    const QString *a) {
  self->setAttributeHSizeType(*a);
}

//  void DomSizePolicy::clearAttributeHSizeType()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_size_policy_clearAttributeHSizeType(
    DomSizePolicy *self) {
  self->clearAttributeHSizeType();
}

//  bool DomSizePolicy::hasAttributeVSizeType() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_size_policy_hasAttributeVSizeType(
    const DomSizePolicy *self) {
  return self->hasAttributeVSizeType();
}

//  QString DomSizePolicy::attributeVSizeType() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_size_policy_attributeVSizeType(
    const DomSizePolicy *self) {
  return new QString(self->attributeVSizeType());
}

//  void DomSizePolicy::setAttributeVSizeType(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_size_policy_setAttributeVSizeType(
    DomSizePolicy *self,
    const QString *a) {
  self->setAttributeVSizeType(*a);
}

//  void DomSizePolicy::clearAttributeVSizeType()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_size_policy_clearAttributeVSizeType(
    DomSizePolicy *self) {
  self->clearAttributeVSizeType();
}

//  int DomSizePolicy::elementHSizeType() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_size_policy_elementHSizeType(const DomSizePolicy *self) {
  return self->elementHSizeType();
}

//  void DomSizePolicy::setElementHSizeType(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_size_policy_setElementHSizeType(
    DomSizePolicy *self,
    int a) {
  self->setElementHSizeType(a);
}

//  bool DomSizePolicy::hasElementHSizeType() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_size_policy_hasElementHSizeType(
    const DomSizePolicy *self) {
  return self->hasElementHSizeType();
}

//  void DomSizePolicy::clearElementHSizeType()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_size_policy_clearElementHSizeType(DomSizePolicy *self) {
  self->clearElementHSizeType();
}

//  int DomSizePolicy::elementVSizeType() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_size_policy_elementVSizeType(const DomSizePolicy *self) {
  return self->elementVSizeType();
}

//  void DomSizePolicy::setElementVSizeType(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_size_policy_setElementVSizeType(
    DomSizePolicy *self,
    int a) {
  self->setElementVSizeType(a);
}

//  bool DomSizePolicy::hasElementVSizeType() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_size_policy_hasElementVSizeType(
    const DomSizePolicy *self) {
  return self->hasElementVSizeType();
}

//  void DomSizePolicy::clearElementVSizeType()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_size_policy_clearElementVSizeType(DomSizePolicy *self) {
  self->clearElementVSizeType();
}

//  int DomSizePolicy::elementHorStretch() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_size_policy_elementHorStretch(
    const DomSizePolicy *self) {
  return self->elementHorStretch();
}

//  void DomSizePolicy::setElementHorStretch(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_size_policy_setElementHorStretch(
    DomSizePolicy *self,
    int a) {
  self->setElementHorStretch(a);
}

//  bool DomSizePolicy::hasElementHorStretch() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_size_policy_hasElementHorStretch(
    const DomSizePolicy *self) {
  return self->hasElementHorStretch();
}

//  void DomSizePolicy::clearElementHorStretch()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_size_policy_clearElementHorStretch(
    DomSizePolicy *self) {
  self->clearElementHorStretch();
}

//  int DomSizePolicy::elementVerStretch() const
extern "C" Q_DECL_EXPORT
int ritual_cute_dom_size_policy_elementVerStretch(
    const DomSizePolicy *self) {
  return self->elementVerStretch();
}

//  void DomSizePolicy::setElementVerStretch(int a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_size_policy_setElementVerStretch(
    DomSizePolicy *self,
    int a) {
  self->setElementVerStretch(a);
}

//  bool DomSizePolicy::hasElementVerStretch() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_size_policy_hasElementVerStretch(
    const DomSizePolicy *self) {
  return self->hasElementVerStretch();
}

//  void DomSizePolicy::clearElementVerStretch()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_size_policy_clearElementVerStretch(
    DomSizePolicy *self) {
  self->clearElementVerStretch();
}
