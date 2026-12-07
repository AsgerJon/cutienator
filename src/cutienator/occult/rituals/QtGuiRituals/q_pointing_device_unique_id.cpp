//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qpointingdevice.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qpointingdevice.h>

//  QPointingDeviceUniqueId::QPointingDeviceUniqueId()
extern "C" Q_DECL_EXPORT
QPointingDeviceUniqueId *ritual_ZN23QPointingDeviceUniqueIdC1Ev() {
  return new QPointingDeviceUniqueId();
}

//  QPointingDeviceUniqueId QPointingDeviceUniqueId::fromNumericId(qint64 id)
extern "C" Q_DECL_EXPORT
QPointingDeviceUniqueId *ritual_ZN23QPointingDeviceUniqueId13fromNumericIdEx(
    qint64 id) {
  return new QPointingDeviceUniqueId(
      QPointingDeviceUniqueId::fromNumericId(
          id));
}

//  bool QPointingDeviceUniqueId::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QPointingDeviceUniqueId7isValidEv(
    const QPointingDeviceUniqueId *self) {
  return self->isValid();
}

//  qint64 QPointingDeviceUniqueId::numericId() const
extern "C" Q_DECL_EXPORT
qint64 ritual_ZNK23QPointingDeviceUniqueId9numericIdEv(
    const QPointingDeviceUniqueId *self) {
  return self->numericId();
}

//  bool operator==(QPointingDeviceUniqueId lhs, QPointingDeviceUniqueId rhs)
extern "C" Q_DECL_EXPORT
bool ritual_Zeq23QPointingDeviceUniqueIdS_(
    const QPointingDeviceUniqueId *lhs,
    const QPointingDeviceUniqueId *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(QPointingDeviceUniqueId lhs, QPointingDeviceUniqueId rhs)
extern "C" Q_DECL_EXPORT
bool ritual_Zne23QPointingDeviceUniqueIdS_(
    const QPointingDeviceUniqueId *lhs,
    const QPointingDeviceUniqueId *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QPointingDeviceUniqueId::~QPointingDeviceUniqueId()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QPointingDeviceUniqueIdD1Ev(QPointingDeviceUniqueId *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPointingDeviceUniqueId::QPointingDeviceUniqueId(const
//      QPointingDeviceUniqueId &other)
extern "C" Q_DECL_EXPORT
QPointingDeviceUniqueId *ritual_ZN23QPointingDeviceUniqueIdC1ERKS_(
    const QPointingDeviceUniqueId *other) {
  return new QPointingDeviceUniqueId(*other);
}

//  reads the data member qint64 QPointingDeviceUniqueId::m_numericId
extern "C" Q_DECL_EXPORT
qint64 ritual_get_23QPointingDeviceUniqueId11m_numericId(
    QPointingDeviceUniqueId *self) {
  return self->m_numericId;
}

//  writes the data member qint64 QPointingDeviceUniqueId::m_numericId
extern "C" Q_DECL_EXPORT
void ritual_set_23QPointingDeviceUniqueId11m_numericId(
    QPointingDeviceUniqueId *self,
    qint64 value) {
  self->m_numericId = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPointingDeviceUniqueId, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPointingDeviceUniqueId() {
  return new QMetaType(QMetaType::fromType<QPointingDeviceUniqueId>());
}

//  the meta-object moc wrote for QPointingDeviceUniqueId, which Qt marks
//      Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPointingDeviceUniqueId() {
  return &QPointingDeviceUniqueId::staticMetaObject;
}
