//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/ui4_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  DomString::DomString()
extern "C" Q_DECL_EXPORT
DomString *ritual_ZN9DomStringC1Ev() {
  return new DomString();
}

//  DomString::~DomString()
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomStringD1Ev(DomString *self) {
  delete self;
}

//  void DomString::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomString4readER16QXmlStreamReader(
    DomString *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomString::write(QXmlStreamWriter &writer, const QString &tagName)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK9DomString5writeER16QXmlStreamWriterRK7QString(
    const DomString *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QString DomString::text() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9DomString4textEv(const DomString *self) {
  return new QString(self->text());
}

//  void DomString::setText(const QString &s)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomString7setTextERK7QString(
    DomString *self,
    const QString *s) {
  self->setText(*s);
}

//  bool DomString::hasAttributeNotr() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9DomString16hasAttributeNotrEv(const DomString *self) {
  return self->hasAttributeNotr();
}

//  QString DomString::attributeNotr() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9DomString13attributeNotrEv(const DomString *self) {
  return new QString(self->attributeNotr());
}

//  void DomString::setAttributeNotr(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomString16setAttributeNotrERK7QString(
    DomString *self,
    const QString *a) {
  self->setAttributeNotr(*a);
}

//  void DomString::clearAttributeNotr()
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomString18clearAttributeNotrEv(DomString *self) {
  self->clearAttributeNotr();
}

//  bool DomString::hasAttributeComment() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9DomString19hasAttributeCommentEv(const DomString *self) {
  return self->hasAttributeComment();
}

//  QString DomString::attributeComment() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9DomString16attributeCommentEv(const DomString *self) {
  return new QString(self->attributeComment());
}

//  void DomString::setAttributeComment(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomString19setAttributeCommentERK7QString(
    DomString *self,
    const QString *a) {
  self->setAttributeComment(*a);
}

//  void DomString::clearAttributeComment()
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomString21clearAttributeCommentEv(DomString *self) {
  self->clearAttributeComment();
}

//  bool DomString::hasAttributeExtraComment() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9DomString24hasAttributeExtraCommentEv(
    const DomString *self) {
  return self->hasAttributeExtraComment();
}

//  QString DomString::attributeExtraComment() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9DomString21attributeExtraCommentEv(
    const DomString *self) {
  return new QString(self->attributeExtraComment());
}

//  void DomString::setAttributeExtraComment(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomString24setAttributeExtraCommentERK7QString(
    DomString *self,
    const QString *a) {
  self->setAttributeExtraComment(*a);
}

//  void DomString::clearAttributeExtraComment()
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomString26clearAttributeExtraCommentEv(DomString *self) {
  self->clearAttributeExtraComment();
}

//  bool DomString::hasAttributeId() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9DomString14hasAttributeIdEv(const DomString *self) {
  return self->hasAttributeId();
}

//  QString DomString::attributeId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9DomString11attributeIdEv(const DomString *self) {
  return new QString(self->attributeId());
}

//  void DomString::setAttributeId(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomString14setAttributeIdERK7QString(
    DomString *self,
    const QString *a) {
  self->setAttributeId(*a);
}

//  void DomString::clearAttributeId()
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomString16clearAttributeIdEv(DomString *self) {
  self->clearAttributeId();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString DomString::m_text
extern "C" Q_DECL_EXPORT
QString *ritual_get_9DomString6m_text(DomString *self) {
  return new QString(self->m_text);
}

//  writes the data member QString DomString::m_text
extern "C" Q_DECL_EXPORT
void ritual_set_9DomString6m_text(DomString *self, const QString *value) {
  self->m_text = *value;
}

//  reads the data member QString DomString::m_attr_notr
extern "C" Q_DECL_EXPORT
QString *ritual_get_9DomString11m_attr_notr(DomString *self) {
  return new QString(self->m_attr_notr);
}

//  writes the data member QString DomString::m_attr_notr
extern "C" Q_DECL_EXPORT
void ritual_set_9DomString11m_attr_notr(
    DomString *self,
    const QString *value) {
  self->m_attr_notr = *value;
}

//  reads the data member bool DomString::m_has_attr_notr
extern "C" Q_DECL_EXPORT
bool ritual_get_9DomString15m_has_attr_notr(DomString *self) {
  return self->m_has_attr_notr;
}

//  writes the data member bool DomString::m_has_attr_notr
extern "C" Q_DECL_EXPORT
void ritual_set_9DomString15m_has_attr_notr(DomString *self, bool value) {
  self->m_has_attr_notr = value;
}

//  reads the data member QString DomString::m_attr_comment
extern "C" Q_DECL_EXPORT
QString *ritual_get_9DomString14m_attr_comment(DomString *self) {
  return new QString(self->m_attr_comment);
}

//  writes the data member QString DomString::m_attr_comment
extern "C" Q_DECL_EXPORT
void ritual_set_9DomString14m_attr_comment(
    DomString *self,
    const QString *value) {
  self->m_attr_comment = *value;
}

//  reads the data member bool DomString::m_has_attr_comment
extern "C" Q_DECL_EXPORT
bool ritual_get_9DomString18m_has_attr_comment(DomString *self) {
  return self->m_has_attr_comment;
}

//  writes the data member bool DomString::m_has_attr_comment
extern "C" Q_DECL_EXPORT
void ritual_set_9DomString18m_has_attr_comment(DomString *self, bool value) {
  self->m_has_attr_comment = value;
}

//  reads the data member QString DomString::m_attr_extraComment
extern "C" Q_DECL_EXPORT
QString *ritual_get_9DomString19m_attr_extraComment(DomString *self) {
  return new QString(self->m_attr_extraComment);
}

//  writes the data member QString DomString::m_attr_extraComment
extern "C" Q_DECL_EXPORT
void ritual_set_9DomString19m_attr_extraComment(
    DomString *self,
    const QString *value) {
  self->m_attr_extraComment = *value;
}

//  reads the data member bool DomString::m_has_attr_extraComment
extern "C" Q_DECL_EXPORT
bool ritual_get_9DomString23m_has_attr_extraComment(DomString *self) {
  return self->m_has_attr_extraComment;
}

//  writes the data member bool DomString::m_has_attr_extraComment
extern "C" Q_DECL_EXPORT
void ritual_set_9DomString23m_has_attr_extraComment(
    DomString *self,
    bool value) {
  self->m_has_attr_extraComment = value;
}

//  reads the data member QString DomString::m_attr_id
extern "C" Q_DECL_EXPORT
QString *ritual_get_9DomString9m_attr_id(DomString *self) {
  return new QString(self->m_attr_id);
}

//  writes the data member QString DomString::m_attr_id
extern "C" Q_DECL_EXPORT
void ritual_set_9DomString9m_attr_id(DomString *self, const QString *value) {
  self->m_attr_id = *value;
}

//  reads the data member bool DomString::m_has_attr_id
extern "C" Q_DECL_EXPORT
bool ritual_get_9DomString13m_has_attr_id(DomString *self) {
  return self->m_has_attr_id;
}

//  writes the data member bool DomString::m_has_attr_id
extern "C" Q_DECL_EXPORT
void ritual_set_9DomString13m_has_attr_id(DomString *self, bool value) {
  self->m_has_attr_id = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomString, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomString() {
  return new QMetaType(QMetaType::fromType<DomString>());
}
