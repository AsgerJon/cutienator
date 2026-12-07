//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qxmlstream.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstream)
#include <QtCore/qxmlstream.h>
#include <QtCore/qstringview.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QXmlStreamNotationDeclaration::QXmlStreamNotationDeclaration()
extern "C" Q_DECL_EXPORT
QXmlStreamNotationDeclaration *ritual_ZN29QXmlStreamNotationDeclarationC1Ev() {
  return new QXmlStreamNotationDeclaration();
}

//  QStringView QXmlStreamNotationDeclaration::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK29QXmlStreamNotationDeclaration4nameEv(
    const QXmlStreamNotationDeclaration *self) {
  return new QString(self->name().toString());
}

//  QStringView QXmlStreamNotationDeclaration::systemId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK29QXmlStreamNotationDeclaration8systemIdEv(
    const QXmlStreamNotationDeclaration *self) {
  return new QString(self->systemId().toString());
}

//  QStringView QXmlStreamNotationDeclaration::publicId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK29QXmlStreamNotationDeclaration8publicIdEv(
    const QXmlStreamNotationDeclaration *self) {
  return new QString(self->publicId().toString());
}

//  bool operator==(const QXmlStreamNotationDeclaration &lhs, const
//      QXmlStreamNotationDeclaration &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK29QXmlStreamNotationDeclarationS1_(
    const QXmlStreamNotationDeclaration *lhs,
    const QXmlStreamNotationDeclaration *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QXmlStreamNotationDeclaration &lhs, const
//      QXmlStreamNotationDeclaration &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK29QXmlStreamNotationDeclarationS1_(
    const QXmlStreamNotationDeclaration *lhs,
    const QXmlStreamNotationDeclaration *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QXmlStreamNotationDeclaration::~QXmlStreamNotationDeclaration()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QXmlStreamNotationDeclarationD1Ev(
    QXmlStreamNotationDeclaration *self) {
  delete self;
}

//  QList<QXmlStreamNotationDeclaration>::QList()
extern "C" Q_DECL_EXPORT
QList<QXmlStreamNotationDeclaration> *ritual_list_make_QXmlStreamNotationDeclaration() {
  return new QList<QXmlStreamNotationDeclaration>();
}

//  void QList<QXmlStreamNotationDeclaration>::append(const
//      QXmlStreamNotationDeclaration &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QXmlStreamNotationDeclaration(
    QList<QXmlStreamNotationDeclaration> *self,
    const QXmlStreamNotationDeclaration *element) {
  self->append(*element);
}

//  qsizetype QList<QXmlStreamNotationDeclaration>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QXmlStreamNotationDeclaration(
    const QList<QXmlStreamNotationDeclaration> *self) {
  return self->size();
}

//  const QXmlStreamNotationDeclaration
//      &QList<QXmlStreamNotationDeclaration>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QXmlStreamNotationDeclaration *ritual_list_at_QXmlStreamNotationDeclaration(
    const QList<QXmlStreamNotationDeclaration> *self,
    long long index) {
  return new QXmlStreamNotationDeclaration(self->at(index));
}

//  QList<QXmlStreamNotationDeclaration>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QXmlStreamNotationDeclaration(
    QList<QXmlStreamNotationDeclaration> *self) {
  delete self;
}

#endif  // QT_CONFIG(xmlstream)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstream)

//  QXmlStreamNotationDeclaration::QXmlStreamNotationDeclaration(const
//      QXmlStreamNotationDeclaration &other)
extern "C" Q_DECL_EXPORT
QXmlStreamNotationDeclaration *ritual_ZN29QXmlStreamNotationDeclarationC1ERKS_(
    const QXmlStreamNotationDeclaration *other) {
  return new QXmlStreamNotationDeclaration(*other);
}

//  reads the data member QtPrivate::QXmlString
//      QXmlStreamNotationDeclaration::m_name
extern "C" Q_DECL_EXPORT
QtPrivate::QXmlString *ritual_get_29QXmlStreamNotationDeclaration6m_name(
    QXmlStreamNotationDeclaration *self) {
  return &self->m_name;
}

//  writes the data member QtPrivate::QXmlString
//      QXmlStreamNotationDeclaration::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_29QXmlStreamNotationDeclaration6m_name(
    QXmlStreamNotationDeclaration *self,
    const QtPrivate::QXmlString *value) {
  self->m_name = *value;
}

//  reads the data member QtPrivate::QXmlString
//      QXmlStreamNotationDeclaration::m_systemId
extern "C" Q_DECL_EXPORT
QtPrivate::QXmlString *ritual_get_29QXmlStreamNotationDeclaration10m_systemId(
    QXmlStreamNotationDeclaration *self) {
  return &self->m_systemId;
}

//  writes the data member QtPrivate::QXmlString
//      QXmlStreamNotationDeclaration::m_systemId
extern "C" Q_DECL_EXPORT
void ritual_set_29QXmlStreamNotationDeclaration10m_systemId(
    QXmlStreamNotationDeclaration *self,
    const QtPrivate::QXmlString *value) {
  self->m_systemId = *value;
}

//  reads the data member QtPrivate::QXmlString
//      QXmlStreamNotationDeclaration::m_publicId
extern "C" Q_DECL_EXPORT
QtPrivate::QXmlString *ritual_get_29QXmlStreamNotationDeclaration10m_publicId(
    QXmlStreamNotationDeclaration *self) {
  return &self->m_publicId;
}

//  writes the data member QtPrivate::QXmlString
//      QXmlStreamNotationDeclaration::m_publicId
extern "C" Q_DECL_EXPORT
void ritual_set_29QXmlStreamNotationDeclaration10m_publicId(
    QXmlStreamNotationDeclaration *self,
    const QtPrivate::QXmlString *value) {
  self->m_publicId = *value;
}

#endif  // QT_CONFIG(xmlstream)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstream)

//  the QMetaType of QXmlStreamNotationDeclaration, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QXmlStreamNotationDeclaration() {
  return new QMetaType(QMetaType::fromType<QXmlStreamNotationDeclaration>());
}

//  the QMetaType of QList<QXmlStreamNotationDeclaration>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QXmlStreamNotationDeclaration() {
  return new QMetaType(QMetaType::fromType<QList<QXmlStreamNotationDeclaration>>());
}

//  the QMetaSequence of QList<QXmlStreamNotationDeclaration>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QXmlStreamNotationDeclaration() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QXmlStreamNotationDeclaration>>());
}

#endif  // QT_CONFIG(xmlstream)
#endif  // QT_CONFIG(xmlstream)
