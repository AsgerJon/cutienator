//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/qplacesupplier.h, Qt 6.12.0. Changes made here are lost.
#include <QtLocation/qplacesupplier.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <QtLocation/qplaceicon.h>

//  QPlaceSupplier::QPlaceSupplier()
extern "C" Q_DECL_EXPORT
QPlaceSupplier *ritual_ZN14QPlaceSupplierC1Ev() {
  return new QPlaceSupplier();
}

//  QPlaceSupplier::QPlaceSupplier(const QPlaceSupplier &other)
extern "C" Q_DECL_EXPORT
QPlaceSupplier *ritual_ZN14QPlaceSupplierC1ERKS_(
    const QPlaceSupplier *other) {
  return new QPlaceSupplier(*other);
}

//  QPlaceSupplier::QPlaceSupplier(QPlaceSupplier &&other)
extern "C" Q_DECL_EXPORT
QPlaceSupplier *ritual_ZN14QPlaceSupplierC1EOS_(QPlaceSupplier *other) {
  return new QPlaceSupplier(std::move(*other));
}

//  QPlaceSupplier::~QPlaceSupplier()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QPlaceSupplierD1Ev(QPlaceSupplier *self) {
  delete self;
}

//  QPlaceSupplier &QPlaceSupplier::operator=(const QPlaceSupplier &other)
extern "C" Q_DECL_EXPORT
QPlaceSupplier *ritual_ZN14QPlaceSupplieraSERKS_(
    QPlaceSupplier *self,
    const QPlaceSupplier *other) {
  return &(self->operator=(*other));
}

//  QPlaceSupplier &QPlaceSupplier::operator=(QPlaceSupplier &&other)
extern "C" Q_DECL_EXPORT
QPlaceSupplier *ritual_ZN14QPlaceSupplieraSEOS_(
    QPlaceSupplier *self,
    QPlaceSupplier *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QPlaceSupplier::swap(QPlaceSupplier &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QPlaceSupplier4swapERS_(
    QPlaceSupplier *self,
    QPlaceSupplier *other) {
  self->swap(*other);
}

//  bool operator==(const QPlaceSupplier &lhs, const QPlaceSupplier &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK14QPlaceSupplierS1_(
    const QPlaceSupplier *lhs,
    const QPlaceSupplier *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QPlaceSupplier &lhs, const QPlaceSupplier &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK14QPlaceSupplierS1_(
    const QPlaceSupplier *lhs,
    const QPlaceSupplier *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QString QPlaceSupplier::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QPlaceSupplier4nameEv(const QPlaceSupplier *self) {
  return new QString(self->name());
}

//  void QPlaceSupplier::setName(const QString &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QPlaceSupplier7setNameERK7QString(
    QPlaceSupplier *self,
    const QString *data) {
  self->setName(*data);
}

//  QString QPlaceSupplier::supplierId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QPlaceSupplier10supplierIdEv(
    const QPlaceSupplier *self) {
  return new QString(self->supplierId());
}

//  void QPlaceSupplier::setSupplierId(const QString &identifier)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QPlaceSupplier13setSupplierIdERK7QString(
    QPlaceSupplier *self,
    const QString *identifier) {
  self->setSupplierId(*identifier);
}

//  QUrl QPlaceSupplier::url() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK14QPlaceSupplier3urlEv(const QPlaceSupplier *self) {
  return new QUrl(self->url());
}

//  void QPlaceSupplier::setUrl(const QUrl &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QPlaceSupplier6setUrlERK4QUrl(
    QPlaceSupplier *self,
    const QUrl *data) {
  self->setUrl(*data);
}

//  QPlaceIcon QPlaceSupplier::icon() const
extern "C" Q_DECL_EXPORT
QPlaceIcon *ritual_ZNK14QPlaceSupplier4iconEv(const QPlaceSupplier *self) {
  return new QPlaceIcon(self->icon());
}

//  void QPlaceSupplier::setIcon(const QPlaceIcon &icon)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QPlaceSupplier7setIconERK10QPlaceIcon(
    QPlaceSupplier *self,
    const QPlaceIcon *icon) {
  self->setIcon(*icon);
}

//  bool QPlaceSupplier::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QPlaceSupplier7isEmptyEv(const QPlaceSupplier *self) {
  return self->isEmpty();
}

//  bool QPlaceSupplier::isEqual(const QPlaceSupplier &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QPlaceSupplier7isEqualERKS_(
    const QPlaceSupplier *self,
    const QPlaceSupplier *other) {
  return self->isEqual(*other);
}

//  Added by hand on 2026-11-30: the rituals of QMap<QString,
//  QPlaceSupplier>, which the cute class calls; written as the generator
//  writes those of other maps.
#include <QtCore/qmap.h>
#include <iterator>

//  QMap<QString, QPlaceSupplier>: QMap<QString, QPlaceSupplier>()
extern "C" Q_DECL_EXPORT
QMap<QString, QPlaceSupplier> *ritual_map_make_QMap_QString_QPlaceSupplier() {
  return new QMap<QString, QPlaceSupplier>();
}

//  QMap<QString, QPlaceSupplier>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_QString_QPlaceSupplier(
    QMap<QString, QPlaceSupplier> *self,
    const QString *key,
    const QPlaceSupplier *value) {
  self->insert(*key, *value);
}

//  QMap<QString, QPlaceSupplier>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_QString_QPlaceSupplier(
    const QMap<QString, QPlaceSupplier> *self) {
  return self->size();
}

//  QMap<QString, QPlaceSupplier>: the key at a place
extern "C" Q_DECL_EXPORT
QString * ritual_map_key_QMap_QString_QPlaceSupplier(
    const QMap<QString, QPlaceSupplier> *self,
    long long index) {
  return new QString(*std::next(self->keyBegin(), index));
}

//  QMap<QString, QPlaceSupplier>: the value at a place
extern "C" Q_DECL_EXPORT
QPlaceSupplier *ritual_map_value_QMap_QString_QPlaceSupplier(
    const QMap<QString, QPlaceSupplier> *self,
    long long index) {
  return new QPlaceSupplier(*std::next(self->constBegin(), index));
}

//  QMap<QString, QPlaceSupplier>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_QString_QPlaceSupplier(
    const QMap<QString, QPlaceSupplier> *self,
    const QString *key) {
  return self->contains(*key);
}

//  QMap<QString, QPlaceSupplier>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QPlaceSupplier *ritual_map_get_QMap_QString_QPlaceSupplier(
    const QMap<QString, QPlaceSupplier> *self,
    const QString *key) {
  return new QPlaceSupplier(self->value(*key));
}

//  QMap<QString, QPlaceSupplier>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_QString_QPlaceSupplier(QMap<QString, QPlaceSupplier> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlaceSupplier, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlaceSupplier() {
  return new QMetaType(QMetaType::fromType<QPlaceSupplier>());
}

//  the meta-object moc wrote for QPlaceSupplier, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPlaceSupplier() {
  return &QPlaceSupplier::staticMetaObject;
}

//  the QMetaType of QMap<QString, QPlaceSupplier>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_QString_QPlaceSupplier() {
  return new QMetaType(QMetaType::fromType<QMap<QString, QPlaceSupplier>>());
}

//  the QMetaAssociation of QMap<QString, QPlaceSupplier>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_QString_QPlaceSupplier() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<QString, QPlaceSupplier>>());
}
