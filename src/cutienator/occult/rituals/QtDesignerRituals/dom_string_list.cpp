//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomStringList, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomStringList::DomStringList()
extern "C" Q_DECL_EXPORT
DomStringList *ritual_cute_dom_string_list_new() {
  return new DomStringList();
}

//  DomStringList::~DomStringList()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_list_delete(DomStringList *self) {
  delete self;
}

//  void DomStringList::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_list_read(
    DomStringList *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomStringList::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_list_write(
    const DomStringList *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomStringList::hasAttributeNotr() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_string_list_hasAttributeNotr(
    const DomStringList *self) {
  return self->hasAttributeNotr();
}

//  QString DomStringList::attributeNotr() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_string_list_attributeNotr(
    const DomStringList *self) {
  return new QString(self->attributeNotr());
}

//  void DomStringList::setAttributeNotr(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_list_setAttributeNotr(
    DomStringList *self,
    const QString *a) {
  self->setAttributeNotr(*a);
}

//  void DomStringList::clearAttributeNotr()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_list_clearAttributeNotr(DomStringList *self) {
  self->clearAttributeNotr();
}

//  bool DomStringList::hasAttributeComment() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_string_list_hasAttributeComment(
    const DomStringList *self) {
  return self->hasAttributeComment();
}

//  QString DomStringList::attributeComment() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_string_list_attributeComment(
    const DomStringList *self) {
  return new QString(self->attributeComment());
}

//  void DomStringList::setAttributeComment(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_list_setAttributeComment(
    DomStringList *self,
    const QString *a) {
  self->setAttributeComment(*a);
}

//  void DomStringList::clearAttributeComment()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_list_clearAttributeComment(DomStringList *self) {
  self->clearAttributeComment();
}

//  bool DomStringList::hasAttributeExtraComment() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_string_list_hasAttributeExtraComment(
    const DomStringList *self) {
  return self->hasAttributeExtraComment();
}

//  QString DomStringList::attributeExtraComment() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_string_list_attributeExtraComment(
    const DomStringList *self) {
  return new QString(self->attributeExtraComment());
}

//  void DomStringList::setAttributeExtraComment(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_list_setAttributeExtraComment(
    DomStringList *self,
    const QString *a) {
  self->setAttributeExtraComment(*a);
}

//  void DomStringList::clearAttributeExtraComment()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_list_clearAttributeExtraComment(
    DomStringList *self) {
  self->clearAttributeExtraComment();
}

//  bool DomStringList::hasAttributeId() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_string_list_hasAttributeId(const DomStringList *self) {
  return self->hasAttributeId();
}

//  QString DomStringList::attributeId() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_string_list_attributeId(const DomStringList *self) {
  return new QString(self->attributeId());
}

//  void DomStringList::setAttributeId(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_list_setAttributeId(
    DomStringList *self,
    const QString *a) {
  self->setAttributeId(*a);
}

//  void DomStringList::clearAttributeId()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_list_clearAttributeId(DomStringList *self) {
  self->clearAttributeId();
}

//  QStringList DomStringList::elementString() const
extern "C" Q_DECL_EXPORT
QStringList *ritual_cute_dom_string_list_elementString(
    const DomStringList *self) {
  return new QStringList(self->elementString());
}

//  void DomStringList::setElementString(const QStringList &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_string_list_setElementString(
    DomStringList *self,
    const QStringList *a) {
  self->setElementString(*a);
}
