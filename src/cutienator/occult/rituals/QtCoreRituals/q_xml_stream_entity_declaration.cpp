//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qxmlstream.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstream)
#include <QtCore/qxmlstream.h>
#include <QtCore/qstringview.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QXmlStreamEntityDeclaration::QXmlStreamEntityDeclaration()
extern "C" Q_DECL_EXPORT
QXmlStreamEntityDeclaration *ritual_ZN27QXmlStreamEntityDeclarationC1Ev() {
  return new QXmlStreamEntityDeclaration();
}

//  QStringView QXmlStreamEntityDeclaration::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK27QXmlStreamEntityDeclaration4nameEv(
    const QXmlStreamEntityDeclaration *self) {
  return new QString(self->name().toString());
}

//  QStringView QXmlStreamEntityDeclaration::notationName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK27QXmlStreamEntityDeclaration12notationNameEv(
    const QXmlStreamEntityDeclaration *self) {
  return new QString(self->notationName().toString());
}

//  QStringView QXmlStreamEntityDeclaration::systemId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK27QXmlStreamEntityDeclaration8systemIdEv(
    const QXmlStreamEntityDeclaration *self) {
  return new QString(self->systemId().toString());
}

//  QStringView QXmlStreamEntityDeclaration::publicId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK27QXmlStreamEntityDeclaration8publicIdEv(
    const QXmlStreamEntityDeclaration *self) {
  return new QString(self->publicId().toString());
}

//  QStringView QXmlStreamEntityDeclaration::value() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK27QXmlStreamEntityDeclaration5valueEv(
    const QXmlStreamEntityDeclaration *self) {
  return new QString(self->value().toString());
}

//  bool operator==(const QXmlStreamEntityDeclaration &lhs, const
//      QXmlStreamEntityDeclaration &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK27QXmlStreamEntityDeclarationS1_(
    const QXmlStreamEntityDeclaration *lhs,
    const QXmlStreamEntityDeclaration *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QXmlStreamEntityDeclaration &lhs, const
//      QXmlStreamEntityDeclaration &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK27QXmlStreamEntityDeclarationS1_(
    const QXmlStreamEntityDeclaration *lhs,
    const QXmlStreamEntityDeclaration *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QXmlStreamEntityDeclaration::~QXmlStreamEntityDeclaration()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QXmlStreamEntityDeclarationD1Ev(
    QXmlStreamEntityDeclaration *self) {
  delete self;
}

//  QList<QXmlStreamEntityDeclaration>::QList()
extern "C" Q_DECL_EXPORT
QList<QXmlStreamEntityDeclaration> *ritual_list_make_QXmlStreamEntityDeclaration() {
  return new QList<QXmlStreamEntityDeclaration>();
}

//  void QList<QXmlStreamEntityDeclaration>::append(const
//      QXmlStreamEntityDeclaration &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QXmlStreamEntityDeclaration(
    QList<QXmlStreamEntityDeclaration> *self,
    const QXmlStreamEntityDeclaration *element) {
  self->append(*element);
}

//  qsizetype QList<QXmlStreamEntityDeclaration>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QXmlStreamEntityDeclaration(
    const QList<QXmlStreamEntityDeclaration> *self) {
  return self->size();
}

//  const QXmlStreamEntityDeclaration
//      &QList<QXmlStreamEntityDeclaration>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QXmlStreamEntityDeclaration *ritual_list_at_QXmlStreamEntityDeclaration(
    const QList<QXmlStreamEntityDeclaration> *self,
    long long index) {
  return new QXmlStreamEntityDeclaration(self->at(index));
}

//  QList<QXmlStreamEntityDeclaration>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QXmlStreamEntityDeclaration(
    QList<QXmlStreamEntityDeclaration> *self) {
  delete self;
}

#endif  // QT_CONFIG(xmlstream)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstream)

//  QXmlStreamEntityDeclaration::QXmlStreamEntityDeclaration(const
//      QXmlStreamEntityDeclaration &other)
extern "C" Q_DECL_EXPORT
QXmlStreamEntityDeclaration *ritual_ZN27QXmlStreamEntityDeclarationC1ERKS_(
    const QXmlStreamEntityDeclaration *other) {
  return new QXmlStreamEntityDeclaration(*other);
}

//  reads the data member QtPrivate::QXmlString
//      QXmlStreamEntityDeclaration::m_name
extern "C" Q_DECL_EXPORT
QtPrivate::QXmlString *ritual_get_27QXmlStreamEntityDeclaration6m_name(
    QXmlStreamEntityDeclaration *self) {
  return &self->m_name;
}

//  writes the data member QtPrivate::QXmlString
//      QXmlStreamEntityDeclaration::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_27QXmlStreamEntityDeclaration6m_name(
    QXmlStreamEntityDeclaration *self,
    const QtPrivate::QXmlString *value) {
  self->m_name = *value;
}

//  reads the data member QtPrivate::QXmlString
//      QXmlStreamEntityDeclaration::m_notationName
extern "C" Q_DECL_EXPORT
QtPrivate::QXmlString *ritual_get_27QXmlStreamEntityDeclaration14m_notationName(
    QXmlStreamEntityDeclaration *self) {
  return &self->m_notationName;
}

//  writes the data member QtPrivate::QXmlString
//      QXmlStreamEntityDeclaration::m_notationName
extern "C" Q_DECL_EXPORT
void ritual_set_27QXmlStreamEntityDeclaration14m_notationName(
    QXmlStreamEntityDeclaration *self,
    const QtPrivate::QXmlString *value) {
  self->m_notationName = *value;
}

//  reads the data member QtPrivate::QXmlString
//      QXmlStreamEntityDeclaration::m_systemId
extern "C" Q_DECL_EXPORT
QtPrivate::QXmlString *ritual_get_27QXmlStreamEntityDeclaration10m_systemId(
    QXmlStreamEntityDeclaration *self) {
  return &self->m_systemId;
}

//  writes the data member QtPrivate::QXmlString
//      QXmlStreamEntityDeclaration::m_systemId
extern "C" Q_DECL_EXPORT
void ritual_set_27QXmlStreamEntityDeclaration10m_systemId(
    QXmlStreamEntityDeclaration *self,
    const QtPrivate::QXmlString *value) {
  self->m_systemId = *value;
}

//  reads the data member QtPrivate::QXmlString
//      QXmlStreamEntityDeclaration::m_publicId
extern "C" Q_DECL_EXPORT
QtPrivate::QXmlString *ritual_get_27QXmlStreamEntityDeclaration10m_publicId(
    QXmlStreamEntityDeclaration *self) {
  return &self->m_publicId;
}

//  writes the data member QtPrivate::QXmlString
//      QXmlStreamEntityDeclaration::m_publicId
extern "C" Q_DECL_EXPORT
void ritual_set_27QXmlStreamEntityDeclaration10m_publicId(
    QXmlStreamEntityDeclaration *self,
    const QtPrivate::QXmlString *value) {
  self->m_publicId = *value;
}

//  reads the data member QtPrivate::QXmlString
//      QXmlStreamEntityDeclaration::m_value
extern "C" Q_DECL_EXPORT
QtPrivate::QXmlString *ritual_get_27QXmlStreamEntityDeclaration7m_value(
    QXmlStreamEntityDeclaration *self) {
  return &self->m_value;
}

//  writes the data member QtPrivate::QXmlString
//      QXmlStreamEntityDeclaration::m_value
extern "C" Q_DECL_EXPORT
void ritual_set_27QXmlStreamEntityDeclaration7m_value(
    QXmlStreamEntityDeclaration *self,
    const QtPrivate::QXmlString *value) {
  self->m_value = *value;
}

#endif  // QT_CONFIG(xmlstream)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstream)

//  the QMetaType of QXmlStreamEntityDeclaration, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QXmlStreamEntityDeclaration() {
  return new QMetaType(QMetaType::fromType<QXmlStreamEntityDeclaration>());
}

//  the QMetaType of QList<QXmlStreamEntityDeclaration>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QXmlStreamEntityDeclaration() {
  return new QMetaType(QMetaType::fromType<QList<QXmlStreamEntityDeclaration>>());
}

//  the QMetaSequence of QList<QXmlStreamEntityDeclaration>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QXmlStreamEntityDeclaration() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QXmlStreamEntityDeclaration>>());
}

#endif  // QT_CONFIG(xmlstream)
#endif  // QT_CONFIG(xmlstream)
