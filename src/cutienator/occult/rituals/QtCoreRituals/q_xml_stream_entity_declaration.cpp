//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qxmlstream.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(xmlstream)
#if QT_CONFIG(xmlstream)
#include <QtCore/qxmlstream.h>
#include <QtCore/qstringview.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetatype.h>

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

//  QXmlStreamEntityDeclaration::QXmlStreamEntityDeclaration(const
//      QXmlStreamEntityDeclaration &other)
extern "C" Q_DECL_EXPORT
QXmlStreamEntityDeclaration *ritual_ZN27QXmlStreamEntityDeclarationC1ERKS_(
    const QXmlStreamEntityDeclaration *other) {
  return new QXmlStreamEntityDeclaration(*other);
}

//  QXmlStreamEntityDeclaration::~QXmlStreamEntityDeclaration()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QXmlStreamEntityDeclarationD1Ev(
    QXmlStreamEntityDeclaration *self) {
  delete self;
}

//  the QMetaType of QXmlStreamEntityDeclaration, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QXmlStreamEntityDeclaration() {
  return new QMetaType(QMetaType::fromType<QXmlStreamEntityDeclaration>());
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
