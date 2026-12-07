//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qaccessible.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(accessibility)
#include <QtGui/qaccessible.h>
#include <cstring>

//  A QAccessibleTableModelChangeEvent that Python can take functions over in. Every QAccessibleTableModelChangeEvent
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleTableModelChangeEventCall0)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
class CuteQAccessibleTableModelChangeEvent : public QAccessibleTableModelChangeEvent {
public:
  using QAccessibleTableModelChangeEvent::QAccessibleTableModelChangeEvent;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK16QAccessibleEvent19accessibleInterfaceEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    return false;
  }

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleEvent::accessibleInterface() const
  QAccessibleInterface *accessibleInterface() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQAccessibleTableModelChangeEventCall0 call = reinterpret_cast<CuteQAccessibleTableModelChangeEventCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QAccessibleInterface *>(given);
    }
    return QAccessibleEvent::accessibleInterface();
  }
#endif  // QT_CONFIG(accessibility)
};

//  QAccessibleTableModelChangeEvent::QAccessibleTableModelChangeEvent(QObjec
//      t *obj, ModelChangeType changeType)
extern "C" Q_DECL_EXPORT
QAccessibleTableModelChangeEvent *ritual_ZN32QAccessibleTableModelChangeEventC1EP7QObjectNS_15ModelChangeTypeE(
    QObject *obj,
    QAccessibleTableModelChangeEvent::ModelChangeType changeType) {
  return new CuteQAccessibleTableModelChangeEvent(obj, changeType);
}

//  QAccessibleTableModelChangeEvent::QAccessibleTableModelChangeEvent(QAcces
//      sibleInterface *iface, ModelChangeType changeType)
extern "C" Q_DECL_EXPORT
QAccessibleTableModelChangeEvent *ritual_ZN32QAccessibleTableModelChangeEventC1EP20QAccessibleInterfaceNS_15ModelChangeTypeE(
    QAccessibleInterface *iface,
    QAccessibleTableModelChangeEvent::ModelChangeType changeType) {
  return new CuteQAccessibleTableModelChangeEvent(iface, changeType);
}

//  QAccessibleTableModelChangeEvent::~QAccessibleTableModelChangeEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN32QAccessibleTableModelChangeEventD1Ev(
    QAccessibleTableModelChangeEvent *self) {
  delete self;
}

//  void QAccessibleTableModelChangeEvent::setModelChangeType(ModelChangeType
//      changeType)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QAccessibleTableModelChangeEvent18setModelChangeTypeENS_15ModelChangeTypeE(
    QAccessibleTableModelChangeEvent *self,
    QAccessibleTableModelChangeEvent::ModelChangeType changeType) {
  self->setModelChangeType(changeType);
}

//  ModelChangeType QAccessibleTableModelChangeEvent::modelChangeType() const
extern "C" Q_DECL_EXPORT
QAccessibleTableModelChangeEvent::ModelChangeType ritual_ZNK32QAccessibleTableModelChangeEvent15modelChangeTypeEv(
    const QAccessibleTableModelChangeEvent *self) {
  return self->modelChangeType();
}

//  void QAccessibleTableModelChangeEvent::setFirstRow(int row)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QAccessibleTableModelChangeEvent11setFirstRowEi(
    QAccessibleTableModelChangeEvent *self,
    int row) {
  self->setFirstRow(row);
}

//  void QAccessibleTableModelChangeEvent::setFirstColumn(int col)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QAccessibleTableModelChangeEvent14setFirstColumnEi(
    QAccessibleTableModelChangeEvent *self,
    int col) {
  self->setFirstColumn(col);
}

//  void QAccessibleTableModelChangeEvent::setLastRow(int row)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QAccessibleTableModelChangeEvent10setLastRowEi(
    QAccessibleTableModelChangeEvent *self,
    int row) {
  self->setLastRow(row);
}

//  void QAccessibleTableModelChangeEvent::setLastColumn(int col)
extern "C" Q_DECL_EXPORT
void ritual_ZN32QAccessibleTableModelChangeEvent13setLastColumnEi(
    QAccessibleTableModelChangeEvent *self,
    int col) {
  self->setLastColumn(col);
}

//  int QAccessibleTableModelChangeEvent::firstRow() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK32QAccessibleTableModelChangeEvent8firstRowEv(
    const QAccessibleTableModelChangeEvent *self) {
  return self->firstRow();
}

//  int QAccessibleTableModelChangeEvent::firstColumn() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK32QAccessibleTableModelChangeEvent11firstColumnEv(
    const QAccessibleTableModelChangeEvent *self) {
  return self->firstColumn();
}

//  int QAccessibleTableModelChangeEvent::lastRow() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK32QAccessibleTableModelChangeEvent7lastRowEv(
    const QAccessibleTableModelChangeEvent *self) {
  return self->lastRow();
}

//  int QAccessibleTableModelChangeEvent::lastColumn() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK32QAccessibleTableModelChangeEvent10lastColumnEv(
    const QAccessibleTableModelChangeEvent *self) {
  return self->lastColumn();
}

//  a Python function taken by a CuteQAccessibleTableModelChangeEvent, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccessibleTableModelChangeEvent(
    QAccessibleTableModelChangeEvent *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccessibleTableModelChangeEvent *>(self)->take(key, call);
}

#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(accessibility)

//  reads the data member ModelChangeType
//      QAccessibleTableModelChangeEvent::m_modelChangeType
extern "C" Q_DECL_EXPORT
QAccessibleTableModelChangeEvent::ModelChangeType ritual_get_32QAccessibleTableModelChangeEvent17m_modelChangeType(
    QAccessibleTableModelChangeEvent *self) {
  return self->m_modelChangeType;
}

//  writes the data member ModelChangeType
//      QAccessibleTableModelChangeEvent::m_modelChangeType
extern "C" Q_DECL_EXPORT
void ritual_set_32QAccessibleTableModelChangeEvent17m_modelChangeType(
    QAccessibleTableModelChangeEvent *self,
    QAccessibleTableModelChangeEvent::ModelChangeType value) {
  self->m_modelChangeType = value;
}

//  reads the data member int QAccessibleTableModelChangeEvent::m_firstRow
extern "C" Q_DECL_EXPORT
int ritual_get_32QAccessibleTableModelChangeEvent10m_firstRow(
    QAccessibleTableModelChangeEvent *self) {
  return self->m_firstRow;
}

//  writes the data member int QAccessibleTableModelChangeEvent::m_firstRow
extern "C" Q_DECL_EXPORT
void ritual_set_32QAccessibleTableModelChangeEvent10m_firstRow(
    QAccessibleTableModelChangeEvent *self,
    int value) {
  self->m_firstRow = value;
}

//  reads the data member int QAccessibleTableModelChangeEvent::m_firstColumn
extern "C" Q_DECL_EXPORT
int ritual_get_32QAccessibleTableModelChangeEvent13m_firstColumn(
    QAccessibleTableModelChangeEvent *self) {
  return self->m_firstColumn;
}

//  writes the data member int
//      QAccessibleTableModelChangeEvent::m_firstColumn
extern "C" Q_DECL_EXPORT
void ritual_set_32QAccessibleTableModelChangeEvent13m_firstColumn(
    QAccessibleTableModelChangeEvent *self,
    int value) {
  self->m_firstColumn = value;
}

//  reads the data member int QAccessibleTableModelChangeEvent::m_lastRow
extern "C" Q_DECL_EXPORT
int ritual_get_32QAccessibleTableModelChangeEvent9m_lastRow(
    QAccessibleTableModelChangeEvent *self) {
  return self->m_lastRow;
}

//  writes the data member int QAccessibleTableModelChangeEvent::m_lastRow
extern "C" Q_DECL_EXPORT
void ritual_set_32QAccessibleTableModelChangeEvent9m_lastRow(
    QAccessibleTableModelChangeEvent *self,
    int value) {
  self->m_lastRow = value;
}

//  reads the data member int QAccessibleTableModelChangeEvent::m_lastColumn
extern "C" Q_DECL_EXPORT
int ritual_get_32QAccessibleTableModelChangeEvent12m_lastColumn(
    QAccessibleTableModelChangeEvent *self) {
  return self->m_lastColumn;
}

//  writes the data member int QAccessibleTableModelChangeEvent::m_lastColumn
extern "C" Q_DECL_EXPORT
void ritual_set_32QAccessibleTableModelChangeEvent12m_lastColumn(
    QAccessibleTableModelChangeEvent *self,
    int value) {
  self->m_lastColumn = value;
}

#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(accessibility)

//  the QMetaType of QAccessibleTableModelChangeEvent, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleTableModelChangeEvent() {
  return new QMetaType(QMetaType::fromType<QAccessibleTableModelChangeEvent>());
}

#endif  // QT_CONFIG(accessibility)
