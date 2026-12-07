//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/qplaceattribute.h, Qt 6.12.0. Changes made here are lost.
#include <QtLocation/qplaceattribute.h>
#include <QtCore/qstring.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QPlaceAttribute::QPlaceAttribute()
extern "C" Q_DECL_EXPORT
QPlaceAttribute *ritual_ZN15QPlaceAttributeC1Ev() {
  return new QPlaceAttribute();
}

//  QPlaceAttribute::QPlaceAttribute(const QPlaceAttribute &other)
extern "C" Q_DECL_EXPORT
QPlaceAttribute *ritual_ZN15QPlaceAttributeC1ERKS_(
    const QPlaceAttribute *other) {
  return new QPlaceAttribute(*other);
}

//  QPlaceAttribute::QPlaceAttribute(QPlaceAttribute &&other)
extern "C" Q_DECL_EXPORT
QPlaceAttribute *ritual_ZN15QPlaceAttributeC1EOS_(QPlaceAttribute *other) {
  return new QPlaceAttribute(std::move(*other));
}

//  QPlaceAttribute::~QPlaceAttribute()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPlaceAttributeD1Ev(QPlaceAttribute *self) {
  delete self;
}

//  QPlaceAttribute &QPlaceAttribute::operator=(const QPlaceAttribute &other)
extern "C" Q_DECL_EXPORT
QPlaceAttribute *ritual_ZN15QPlaceAttributeaSERKS_(
    QPlaceAttribute *self,
    const QPlaceAttribute *other) {
  return &(self->operator=(*other));
}

//  QPlaceAttribute &QPlaceAttribute::operator=(QPlaceAttribute &&other)
extern "C" Q_DECL_EXPORT
QPlaceAttribute *ritual_ZN15QPlaceAttributeaSEOS_(
    QPlaceAttribute *self,
    QPlaceAttribute *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QPlaceAttribute::swap(QPlaceAttribute &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPlaceAttribute4swapERS_(
    QPlaceAttribute *self,
    QPlaceAttribute *other) {
  self->swap(*other);
}

//  bool operator==(const QPlaceAttribute &lhs, const QPlaceAttribute &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK15QPlaceAttributeS1_(
    const QPlaceAttribute *lhs,
    const QPlaceAttribute *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QPlaceAttribute &lhs, const QPlaceAttribute &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK15QPlaceAttributeS1_(
    const QPlaceAttribute *lhs,
    const QPlaceAttribute *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QString QPlaceAttribute::label() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QPlaceAttribute5labelEv(const QPlaceAttribute *self) {
  return new QString(self->label());
}

//  void QPlaceAttribute::setLabel(const QString &label)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPlaceAttribute8setLabelERK7QString(
    QPlaceAttribute *self,
    const QString *label) {
  self->setLabel(*label);
}

//  QString QPlaceAttribute::text() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QPlaceAttribute4textEv(const QPlaceAttribute *self) {
  return new QString(self->text());
}

//  void QPlaceAttribute::setText(const QString &text)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QPlaceAttribute7setTextERK7QString(
    QPlaceAttribute *self,
    const QString *text) {
  self->setText(*text);
}

//  bool QPlaceAttribute::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QPlaceAttribute7isEmptyEv(const QPlaceAttribute *self) {
  return self->isEmpty();
}

//  bool QPlaceAttribute::isEqual(const QPlaceAttribute &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QPlaceAttribute7isEqualERKS_(
    const QPlaceAttribute *self,
    const QPlaceAttribute *other) {
  return self->isEqual(*other);
}

//  QMap<QString, QPlaceAttribute>: QMap<QString, QPlaceAttribute>()
extern "C" Q_DECL_EXPORT
QMap<QString, QPlaceAttribute> *ritual_map_make_QMap_QString_QPlaceAttribute() {
  return new QMap<QString, QPlaceAttribute>();
}

//  QMap<QString, QPlaceAttribute>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_QString_QPlaceAttribute(
    QMap<QString, QPlaceAttribute> *self,
    const QString *key,
    const QPlaceAttribute *value) {
  self->insert(*key, *value);
}

//  QMap<QString, QPlaceAttribute>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_QString_QPlaceAttribute(
    const QMap<QString, QPlaceAttribute> *self) {
  return self->size();
}

//  QMap<QString, QPlaceAttribute>: the key at a place
extern "C" Q_DECL_EXPORT
QString *ritual_map_key_QMap_QString_QPlaceAttribute(
    const QMap<QString, QPlaceAttribute> *self,
    long long index) {
  return new QString(*std::next(self->keyBegin(), index));
}

//  QMap<QString, QPlaceAttribute>: the value at a place
extern "C" Q_DECL_EXPORT
QPlaceAttribute *ritual_map_value_QMap_QString_QPlaceAttribute(
    const QMap<QString, QPlaceAttribute> *self,
    long long index) {
  return new QPlaceAttribute(*std::next(self->constBegin(), index));
}

//  QMap<QString, QPlaceAttribute>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_QString_QPlaceAttribute(
    const QMap<QString, QPlaceAttribute> *self,
    const QString *key) {
  return self->contains(*key);
}

//  QMap<QString, QPlaceAttribute>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QPlaceAttribute *ritual_map_get_QMap_QString_QPlaceAttribute(
    const QMap<QString, QPlaceAttribute> *self,
    const QString *key) {
  return new QPlaceAttribute(self->value(*key));
}

//  QMap<QString, QPlaceAttribute>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_QString_QPlaceAttribute(
    QMap<QString, QPlaceAttribute> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlaceAttribute, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlaceAttribute() {
  return new QMetaType(QMetaType::fromType<QPlaceAttribute>());
}

//  the meta-object moc wrote for QPlaceAttribute, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPlaceAttribute() {
  return &QPlaceAttribute::staticMetaObject;
}

//  the QMetaType of QMap<QString, QPlaceAttribute>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_QString_QPlaceAttribute() {
  return new QMetaType(QMetaType::fromType<QMap<QString, QPlaceAttribute>>());
}

//  the QMetaAssociation of QMap<QString, QPlaceAttribute>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_QString_QPlaceAttribute() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<QString, QPlaceAttribute>>());
}
