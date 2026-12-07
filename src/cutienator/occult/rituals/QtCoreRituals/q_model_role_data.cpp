//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qabstractitemmodel.h, Qt 6.12.0. Edited by hand on 2026-11-25:
//  added by hand, instances of templates of the class: 5. Kept as it is when
//  the generator runs again.
#include <QtCore/qglobal.h>
#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qvariant.h>

//  QModelRoleData::QModelRoleData(int role)
extern "C" Q_DECL_EXPORT
QModelRoleData *ritual_ZN14QModelRoleDataC1Ei(int role) {
  return new QModelRoleData(role);
}

//  int QModelRoleData::role() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QModelRoleData4roleEv(const QModelRoleData *self) {
  return self->role();
}

//  QVariant &QModelRoleData::data()
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZN14QModelRoleData4dataEv(QModelRoleData *self) {
  return &(self->data());
}

//  const QVariant &QModelRoleData::data() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK14QModelRoleData4dataEv(const QModelRoleData *self) {
  return new QVariant(self->data());
}

//  void QModelRoleData::clearData()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QModelRoleData9clearDataEv(QModelRoleData *self) {
  self->clearData();
}

//  QModelRoleData::~QModelRoleData()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QModelRoleDataD1Ev(QModelRoleData *self) {
  delete self;
}

//  void QModelRoleData::setData<int>(int &&value)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QModelRoleData7setDataIiEEvOT_(
    QModelRoleData *self,
    int value) {
  self->setData<int>(int(value));
}

//  void QModelRoleData::setData<double>(double &&value)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QModelRoleData7setDataIdEEvOT_(
    QModelRoleData *self,
    double value) {
  self->setData<double>(double(value));
}

//  void QModelRoleData::setData<bool>(bool &&value)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QModelRoleData7setDataIbEEvOT_(
    QModelRoleData *self,
    bool value) {
  self->setData<bool>(bool(value));
}

//  void QModelRoleData::setData<QString>(QString &&value)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QModelRoleData7setDataI7QStringEEvOT_(
    QModelRoleData *self,
    const QString *value) {
  self->setData<QString>(QString(*value));
}

//  void QModelRoleData::setData<QVariant>(QVariant &&value)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QModelRoleData7setDataI8QVariantEEvOT_(
    QModelRoleData *self,
    const QVariant *value) {
  self->setData<QVariant>(QVariant(*value));
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)

//  QModelRoleData::QModelRoleData(const QModelRoleData &other)
extern "C" Q_DECL_EXPORT
QModelRoleData *ritual_ZN14QModelRoleDataC1ERKS_(
    const QModelRoleData *other) {
  return new QModelRoleData(*other);
}

//  reads the data member int QModelRoleData::m_role
extern "C" Q_DECL_EXPORT
int ritual_get_14QModelRoleData6m_role(QModelRoleData *self) {
  return self->m_role;
}

//  writes the data member int QModelRoleData::m_role
extern "C" Q_DECL_EXPORT
void ritual_set_14QModelRoleData6m_role(QModelRoleData *self, int value) {
  self->m_role = value;
}

//  reads the data member QVariant QModelRoleData::m_data
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_14QModelRoleData6m_data(QModelRoleData *self) {
  return &self->m_data;
}

//  writes the data member QVariant QModelRoleData::m_data
extern "C" Q_DECL_EXPORT
void ritual_set_14QModelRoleData6m_data(
    QModelRoleData *self,
    const QVariant *value) {
  self->m_data = *value;
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(itemmodel)
#if QT_CONFIG(itemmodel)

//  the QMetaType of QModelRoleData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QModelRoleData() {
  return new QMetaType(QMetaType::fromType<QModelRoleData>());
}

#endif  // QT_CONFIG(itemmodel)
#endif  // QT_CONFIG(itemmodel)
