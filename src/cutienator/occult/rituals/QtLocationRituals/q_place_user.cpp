//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/qplaceuser.h, Qt 6.12.0. Changes made here are lost.
#include <QtLocation/qplaceuser.h>
#include <QtCore/qstring.h>

//  QPlaceUser::QPlaceUser()
extern "C" Q_DECL_EXPORT
QPlaceUser *ritual_ZN10QPlaceUserC1Ev() {
  return new QPlaceUser();
}

//  QPlaceUser::QPlaceUser(const QPlaceUser &other)
extern "C" Q_DECL_EXPORT
QPlaceUser *ritual_ZN10QPlaceUserC1ERKS_(const QPlaceUser *other) {
  return new QPlaceUser(*other);
}

//  QPlaceUser::QPlaceUser(QPlaceUser &&other)
extern "C" Q_DECL_EXPORT
QPlaceUser *ritual_ZN10QPlaceUserC1EOS_(QPlaceUser *other) {
  return new QPlaceUser(std::move(*other));
}

//  QPlaceUser::~QPlaceUser()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QPlaceUserD1Ev(QPlaceUser *self) {
  delete self;
}

//  QPlaceUser &QPlaceUser::operator=(const QPlaceUser &other)
extern "C" Q_DECL_EXPORT
QPlaceUser *ritual_ZN10QPlaceUseraSERKS_(
    QPlaceUser *self,
    const QPlaceUser *other) {
  return &(self->operator=(*other));
}

//  QPlaceUser &QPlaceUser::operator=(QPlaceUser &&other)
extern "C" Q_DECL_EXPORT
QPlaceUser *ritual_ZN10QPlaceUseraSEOS_(
    QPlaceUser *self,
    QPlaceUser *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QPlaceUser::swap(QPlaceUser &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QPlaceUser4swapERS_(QPlaceUser *self, QPlaceUser *other) {
  self->swap(*other);
}

//  bool operator==(const QPlaceUser &lhs, const QPlaceUser &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK10QPlaceUserS1_(
    const QPlaceUser *lhs,
    const QPlaceUser *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QPlaceUser &lhs, const QPlaceUser &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK10QPlaceUserS1_(
    const QPlaceUser *lhs,
    const QPlaceUser *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QString QPlaceUser::userId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10QPlaceUser6userIdEv(const QPlaceUser *self) {
  return new QString(self->userId());
}

//  void QPlaceUser::setUserId(const QString &identifier)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QPlaceUser9setUserIdERK7QString(
    QPlaceUser *self,
    const QString *identifier) {
  self->setUserId(*identifier);
}

//  QString QPlaceUser::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK10QPlaceUser4nameEv(const QPlaceUser *self) {
  return new QString(self->name());
}

//  void QPlaceUser::setName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QPlaceUser7setNameERK7QString(
    QPlaceUser *self,
    const QString *name) {
  self->setName(*name);
}

//  bool QPlaceUser::isEqual(const QPlaceUser &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QPlaceUser7isEqualERKS_(
    const QPlaceUser *self,
    const QPlaceUser *other) {
  return self->isEqual(*other);
}

//  Added by hand on 2026-11-30: the rituals of QMap<QString, QPlaceUser>,
//  which the cute class calls; written as the generator writes those of
//  other maps.
#include <QtCore/qmap.h>
#include <iterator>

//  QMap<QString, QPlaceUser>: QMap<QString, QPlaceUser>()
extern "C" Q_DECL_EXPORT
QMap<QString, QPlaceUser> *ritual_map_make_QMap_QString_QPlaceUser() {
  return new QMap<QString, QPlaceUser>();
}

//  QMap<QString, QPlaceUser>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QMap_QString_QPlaceUser(
    QMap<QString, QPlaceUser> *self,
    const QString *key,
    const QPlaceUser *value) {
  self->insert(*key, *value);
}

//  QMap<QString, QPlaceUser>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QMap_QString_QPlaceUser(
    const QMap<QString, QPlaceUser> *self) {
  return self->size();
}

//  QMap<QString, QPlaceUser>: the key at a place
extern "C" Q_DECL_EXPORT
QString * ritual_map_key_QMap_QString_QPlaceUser(
    const QMap<QString, QPlaceUser> *self,
    long long index) {
  return new QString(*std::next(self->keyBegin(), index));
}

//  QMap<QString, QPlaceUser>: the value at a place
extern "C" Q_DECL_EXPORT
QPlaceUser *ritual_map_value_QMap_QString_QPlaceUser(
    const QMap<QString, QPlaceUser> *self,
    long long index) {
  return new QPlaceUser(*std::next(self->constBegin(), index));
}

//  QMap<QString, QPlaceUser>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QMap_QString_QPlaceUser(
    const QMap<QString, QPlaceUser> *self,
    const QString *key) {
  return self->contains(*key);
}

//  QMap<QString, QPlaceUser>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QPlaceUser *ritual_map_get_QMap_QString_QPlaceUser(
    const QMap<QString, QPlaceUser> *self,
    const QString *key) {
  return new QPlaceUser(self->value(*key));
}

//  QMap<QString, QPlaceUser>: ~QMap()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QMap_QString_QPlaceUser(QMap<QString, QPlaceUser> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlaceUser, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlaceUser() {
  return new QMetaType(QMetaType::fromType<QPlaceUser>());
}

//  the meta-object moc wrote for QPlaceUser, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPlaceUser() {
  return &QPlaceUser::staticMetaObject;
}

//  the QMetaType of QMap<QString, QPlaceUser>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QMap_QString_QPlaceUser() {
  return new QMetaType(QMetaType::fromType<QMap<QString, QPlaceUser>>());
}

//  the QMetaAssociation of QMap<QString, QPlaceUser>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QMap_QString_QPlaceUser() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QMap<QString, QPlaceUser>>());
}
