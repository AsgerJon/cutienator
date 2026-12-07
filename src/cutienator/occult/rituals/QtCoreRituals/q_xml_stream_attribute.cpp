//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qxmlstream.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstream)
#include <QtCore/qxmlstream.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringview.h>

//  QXmlStreamAttribute::QXmlStreamAttribute()
extern "C" Q_DECL_EXPORT
QXmlStreamAttribute *ritual_ZN19QXmlStreamAttributeC1Ev() {
  return new QXmlStreamAttribute();
}

//  QXmlStreamAttribute::QXmlStreamAttribute(const QString &qualifiedName,
//      const QString &value)
extern "C" Q_DECL_EXPORT
QXmlStreamAttribute *ritual_ZN19QXmlStreamAttributeC1ERK7QStringS2_(
    const QString *qualifiedName,
    const QString *value) {
  return new QXmlStreamAttribute(*qualifiedName, *value);
}

//  QXmlStreamAttribute::QXmlStreamAttribute(const QString &namespaceUri,
//      const QString &name, const QString &value)
extern "C" Q_DECL_EXPORT
QXmlStreamAttribute *ritual_ZN19QXmlStreamAttributeC1ERK7QStringS2_S2_(
    const QString *namespaceUri,
    const QString *name,
    const QString *value) {
  return new QXmlStreamAttribute(*namespaceUri, *name, *value);
}

//  QStringView QXmlStreamAttribute::namespaceUri() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK19QXmlStreamAttribute12namespaceUriEv(
    const QXmlStreamAttribute *self) {
  return new QString(self->namespaceUri().toString());
}

//  QStringView QXmlStreamAttribute::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK19QXmlStreamAttribute4nameEv(
    const QXmlStreamAttribute *self) {
  return new QString(self->name().toString());
}

//  QStringView QXmlStreamAttribute::qualifiedName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK19QXmlStreamAttribute13qualifiedNameEv(
    const QXmlStreamAttribute *self) {
  return new QString(self->qualifiedName().toString());
}

//  QStringView QXmlStreamAttribute::prefix() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK19QXmlStreamAttribute6prefixEv(
    const QXmlStreamAttribute *self) {
  return new QString(self->prefix().toString());
}

//  QStringView QXmlStreamAttribute::value() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK19QXmlStreamAttribute5valueEv(
    const QXmlStreamAttribute *self) {
  return new QString(self->value().toString());
}

//  bool QXmlStreamAttribute::isDefault() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QXmlStreamAttribute9isDefaultEv(
    const QXmlStreamAttribute *self) {
  return self->isDefault();
}

//  bool operator==(const QXmlStreamAttribute &lhs, const QXmlStreamAttribute
//      &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK19QXmlStreamAttributeS1_(
    const QXmlStreamAttribute *lhs,
    const QXmlStreamAttribute *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QXmlStreamAttribute &lhs, const QXmlStreamAttribute
//      &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK19QXmlStreamAttributeS1_(
    const QXmlStreamAttribute *lhs,
    const QXmlStreamAttribute *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QXmlStreamAttribute::~QXmlStreamAttribute()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QXmlStreamAttributeD1Ev(QXmlStreamAttribute *self) {
  delete self;
}

#endif  // QT_CONFIG(xmlstream)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstream)

//  QXmlStreamAttribute::QXmlStreamAttribute(const QXmlStreamAttribute
//      &other)
extern "C" Q_DECL_EXPORT
QXmlStreamAttribute *ritual_ZN19QXmlStreamAttributeC1ERKS_(
    const QXmlStreamAttribute *other) {
  return new QXmlStreamAttribute(*other);
}

//  reads the data member QtPrivate::QXmlString QXmlStreamAttribute::m_name
extern "C" Q_DECL_EXPORT
QtPrivate::QXmlString *ritual_get_19QXmlStreamAttribute6m_name(
    QXmlStreamAttribute *self) {
  return &self->m_name;
}

//  writes the data member QtPrivate::QXmlString QXmlStreamAttribute::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_19QXmlStreamAttribute6m_name(
    QXmlStreamAttribute *self,
    const QtPrivate::QXmlString *value) {
  self->m_name = *value;
}

//  reads the data member QtPrivate::QXmlString
//      QXmlStreamAttribute::m_namespaceUri
extern "C" Q_DECL_EXPORT
QtPrivate::QXmlString *ritual_get_19QXmlStreamAttribute14m_namespaceUri(
    QXmlStreamAttribute *self) {
  return &self->m_namespaceUri;
}

//  writes the data member QtPrivate::QXmlString
//      QXmlStreamAttribute::m_namespaceUri
extern "C" Q_DECL_EXPORT
void ritual_set_19QXmlStreamAttribute14m_namespaceUri(
    QXmlStreamAttribute *self,
    const QtPrivate::QXmlString *value) {
  self->m_namespaceUri = *value;
}

//  reads the data member QtPrivate::QXmlString
//      QXmlStreamAttribute::m_qualifiedName
extern "C" Q_DECL_EXPORT
QtPrivate::QXmlString *ritual_get_19QXmlStreamAttribute15m_qualifiedName(
    QXmlStreamAttribute *self) {
  return &self->m_qualifiedName;
}

//  writes the data member QtPrivate::QXmlString
//      QXmlStreamAttribute::m_qualifiedName
extern "C" Q_DECL_EXPORT
void ritual_set_19QXmlStreamAttribute15m_qualifiedName(
    QXmlStreamAttribute *self,
    const QtPrivate::QXmlString *value) {
  self->m_qualifiedName = *value;
}

//  reads the data member QtPrivate::QXmlString QXmlStreamAttribute::m_value
extern "C" Q_DECL_EXPORT
QtPrivate::QXmlString *ritual_get_19QXmlStreamAttribute7m_value(
    QXmlStreamAttribute *self) {
  return &self->m_value;
}

//  writes the data member QtPrivate::QXmlString QXmlStreamAttribute::m_value
extern "C" Q_DECL_EXPORT
void ritual_set_19QXmlStreamAttribute7m_value(
    QXmlStreamAttribute *self,
    const QtPrivate::QXmlString *value) {
  self->m_value = *value;
}

//  reads the data member uint QXmlStreamAttribute::m_isDefault
extern "C" Q_DECL_EXPORT
uint ritual_get_19QXmlStreamAttribute11m_isDefault(
    QXmlStreamAttribute *self) {
  return self->m_isDefault;
}

//  writes the data member uint QXmlStreamAttribute::m_isDefault
extern "C" Q_DECL_EXPORT
void ritual_set_19QXmlStreamAttribute11m_isDefault(
    QXmlStreamAttribute *self,
    uint value) {
  self->m_isDefault = value;
}

#endif  // QT_CONFIG(xmlstream)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstream)

//  the QMetaType of QXmlStreamAttribute, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QXmlStreamAttribute() {
  return new QMetaType(QMetaType::fromType<QXmlStreamAttribute>());
}

#endif  // QT_CONFIG(xmlstream)
#endif  // QT_CONFIG(xmlstream)
