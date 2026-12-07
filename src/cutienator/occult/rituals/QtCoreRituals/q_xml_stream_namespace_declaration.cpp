//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qxmlstream.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstream)
#include <QtCore/qxmlstream.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringview.h>
#include <QtCore/qlist.h>

//  QXmlStreamNamespaceDeclaration::QXmlStreamNamespaceDeclaration()
extern "C" Q_DECL_EXPORT
QXmlStreamNamespaceDeclaration *ritual_ZN30QXmlStreamNamespaceDeclarationC1Ev() {
  return new QXmlStreamNamespaceDeclaration();
}

//  QXmlStreamNamespaceDeclaration::QXmlStreamNamespaceDeclaration(const
//      QString &prefix, const QString &namespaceUri)
extern "C" Q_DECL_EXPORT
QXmlStreamNamespaceDeclaration *ritual_ZN30QXmlStreamNamespaceDeclarationC1ERK7QStringS2_(
    const QString *prefix,
    const QString *namespaceUri) {
  return new QXmlStreamNamespaceDeclaration(*prefix, *namespaceUri);
}

//  QStringView QXmlStreamNamespaceDeclaration::prefix() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK30QXmlStreamNamespaceDeclaration6prefixEv(
    const QXmlStreamNamespaceDeclaration *self) {
  return new QString(self->prefix().toString());
}

//  QStringView QXmlStreamNamespaceDeclaration::namespaceUri() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK30QXmlStreamNamespaceDeclaration12namespaceUriEv(
    const QXmlStreamNamespaceDeclaration *self) {
  return new QString(self->namespaceUri().toString());
}

//  bool operator==(const QXmlStreamNamespaceDeclaration &lhs, const
//      QXmlStreamNamespaceDeclaration &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK30QXmlStreamNamespaceDeclarationS1_(
    const QXmlStreamNamespaceDeclaration *lhs,
    const QXmlStreamNamespaceDeclaration *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QXmlStreamNamespaceDeclaration &lhs, const
//      QXmlStreamNamespaceDeclaration &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK30QXmlStreamNamespaceDeclarationS1_(
    const QXmlStreamNamespaceDeclaration *lhs,
    const QXmlStreamNamespaceDeclaration *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QXmlStreamNamespaceDeclaration::~QXmlStreamNamespaceDeclaration()
extern "C" Q_DECL_EXPORT
void ritual_ZN30QXmlStreamNamespaceDeclarationD1Ev(
    QXmlStreamNamespaceDeclaration *self) {
  delete self;
}

//  QList<QXmlStreamNamespaceDeclaration>::QList()
extern "C" Q_DECL_EXPORT
QList<QXmlStreamNamespaceDeclaration> *ritual_list_make_QXmlStreamNamespaceDeclaration() {
  return new QList<QXmlStreamNamespaceDeclaration>();
}

//  void QList<QXmlStreamNamespaceDeclaration>::append(const
//      QXmlStreamNamespaceDeclaration &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QXmlStreamNamespaceDeclaration(
    QList<QXmlStreamNamespaceDeclaration> *self,
    const QXmlStreamNamespaceDeclaration *element) {
  self->append(*element);
}

//  qsizetype QList<QXmlStreamNamespaceDeclaration>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QXmlStreamNamespaceDeclaration(
    const QList<QXmlStreamNamespaceDeclaration> *self) {
  return self->size();
}

//  const QXmlStreamNamespaceDeclaration
//      &QList<QXmlStreamNamespaceDeclaration>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QXmlStreamNamespaceDeclaration *ritual_list_at_QXmlStreamNamespaceDeclaration(
    const QList<QXmlStreamNamespaceDeclaration> *self,
    long long index) {
  return new QXmlStreamNamespaceDeclaration(self->at(index));
}

//  QList<QXmlStreamNamespaceDeclaration>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QXmlStreamNamespaceDeclaration(
    QList<QXmlStreamNamespaceDeclaration> *self) {
  delete self;
}

#endif  // QT_CONFIG(xmlstream)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstream)

//  QXmlStreamNamespaceDeclaration::QXmlStreamNamespaceDeclaration(const
//      QXmlStreamNamespaceDeclaration &other)
extern "C" Q_DECL_EXPORT
QXmlStreamNamespaceDeclaration *ritual_ZN30QXmlStreamNamespaceDeclarationC1ERKS_(
    const QXmlStreamNamespaceDeclaration *other) {
  return new QXmlStreamNamespaceDeclaration(*other);
}

//  reads the data member QtPrivate::QXmlString
//      QXmlStreamNamespaceDeclaration::m_prefix
extern "C" Q_DECL_EXPORT
QtPrivate::QXmlString *ritual_get_30QXmlStreamNamespaceDeclaration8m_prefix(
    QXmlStreamNamespaceDeclaration *self) {
  return &self->m_prefix;
}

//  writes the data member QtPrivate::QXmlString
//      QXmlStreamNamespaceDeclaration::m_prefix
extern "C" Q_DECL_EXPORT
void ritual_set_30QXmlStreamNamespaceDeclaration8m_prefix(
    QXmlStreamNamespaceDeclaration *self,
    const QtPrivate::QXmlString *value) {
  self->m_prefix = *value;
}

//  reads the data member QtPrivate::QXmlString
//      QXmlStreamNamespaceDeclaration::m_namespaceUri
extern "C" Q_DECL_EXPORT
QtPrivate::QXmlString *ritual_get_30QXmlStreamNamespaceDeclaration14m_namespaceUri(
    QXmlStreamNamespaceDeclaration *self) {
  return &self->m_namespaceUri;
}

//  writes the data member QtPrivate::QXmlString
//      QXmlStreamNamespaceDeclaration::m_namespaceUri
extern "C" Q_DECL_EXPORT
void ritual_set_30QXmlStreamNamespaceDeclaration14m_namespaceUri(
    QXmlStreamNamespaceDeclaration *self,
    const QtPrivate::QXmlString *value) {
  self->m_namespaceUri = *value;
}

#endif  // QT_CONFIG(xmlstream)
#endif  // QT_CONFIG(xmlstream)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstream)

//  the QMetaType of QXmlStreamNamespaceDeclaration, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QXmlStreamNamespaceDeclaration() {
  return new QMetaType(QMetaType::fromType<QXmlStreamNamespaceDeclaration>());
}

//  the QMetaType of QList<QXmlStreamNamespaceDeclaration>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QXmlStreamNamespaceDeclaration() {
  return new QMetaType(QMetaType::fromType<QList<QXmlStreamNamespaceDeclaration>>());
}

//  the QMetaSequence of QList<QXmlStreamNamespaceDeclaration>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QXmlStreamNamespaceDeclaration() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QXmlStreamNamespaceDeclaration>>());
}

#endif  // QT_CONFIG(xmlstream)
#endif  // QT_CONFIG(xmlstream)
