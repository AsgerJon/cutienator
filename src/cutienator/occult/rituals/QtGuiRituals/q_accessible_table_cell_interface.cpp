//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qaccessible.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(accessibility)
#include <QtGui/qaccessible.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QAccessibleTableCellInterface that Python can take functions over in. Every QAccessibleTableCellInterface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(accessibility)
typedef bool (*CuteQAccessibleTableCellInterfaceCall0)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QList<QAccessibleInterface *> * (*CuteQAccessibleTableCellInterfaceCall1)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QList<QAccessibleInterface *> * (*CuteQAccessibleTableCellInterfaceCall2)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleTableCellInterfaceCall3)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleTableCellInterfaceCall4)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleTableCellInterfaceCall5)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleTableCellInterfaceCall6)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleTableCellInterfaceCall7)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
class CuteQAccessibleTableCellInterface : public QAccessibleTableCellInterface {
public:
  using QAccessibleTableCellInterface::QAccessibleTableCellInterface;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK29QAccessibleTableCellInterface10isSelectedEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK29QAccessibleTableCellInterface17columnHeaderCellsEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK29QAccessibleTableCellInterface14rowHeaderCellsEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK29QAccessibleTableCellInterface11columnIndexEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK29QAccessibleTableCellInterface8rowIndexEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK29QAccessibleTableCellInterface12columnExtentEv")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK29QAccessibleTableCellInterface9rowExtentEv")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK29QAccessibleTableCellInterface5tableEv")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    return false;
  }

#if QT_CONFIG(accessibility)
  //  bool QAccessibleTableCellInterface::isSelected() const
  bool isSelected() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAccessibleTableCellInterfaceCall0 cuteCall = reinterpret_cast<CuteQAccessibleTableCellInterfaceCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QList<QAccessibleInterface *>
  //      QAccessibleTableCellInterface::columnHeaderCells() const
  QList<QAccessibleInterface *> columnHeaderCells() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAccessibleTableCellInterfaceCall1 cuteCall = reinterpret_cast<CuteQAccessibleTableCellInterfaceCall1>(taken[1]);
      const QList<QAccessibleInterface *> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return {};
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QList<QAccessibleInterface *>
  //      QAccessibleTableCellInterface::rowHeaderCells() const
  QList<QAccessibleInterface *> rowHeaderCells() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAccessibleTableCellInterfaceCall2 cuteCall = reinterpret_cast<CuteQAccessibleTableCellInterfaceCall2>(taken[2]);
      const QList<QAccessibleInterface *> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return {};
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleTableCellInterface::columnIndex() const
  int columnIndex() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAccessibleTableCellInterfaceCall3 cuteCall = reinterpret_cast<CuteQAccessibleTableCellInterfaceCall3>(taken[3]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleTableCellInterface::rowIndex() const
  int rowIndex() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAccessibleTableCellInterfaceCall4 cuteCall = reinterpret_cast<CuteQAccessibleTableCellInterfaceCall4>(taken[4]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleTableCellInterface::columnExtent() const
  int columnExtent() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAccessibleTableCellInterfaceCall5 cuteCall = reinterpret_cast<CuteQAccessibleTableCellInterfaceCall5>(taken[5]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleTableCellInterface::rowExtent() const
  int rowExtent() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAccessibleTableCellInterfaceCall6 cuteCall = reinterpret_cast<CuteQAccessibleTableCellInterfaceCall6>(taken[6]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleTableCellInterface::table() const
  QAccessibleInterface *table() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAccessibleTableCellInterfaceCall7 cuteCall = reinterpret_cast<CuteQAccessibleTableCellInterfaceCall7>(taken[7]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return nullptr;
  }
#endif  // QT_CONFIG(accessibility)
};

//  QAccessibleTableCellInterface::~QAccessibleTableCellInterface()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QAccessibleTableCellInterfaceD1Ev(
    QAccessibleTableCellInterface *self) {
  delete self;
}

//  bool QAccessibleTableCellInterface::isSelected() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK29QAccessibleTableCellInterface10isSelectedEv(
    const QAccessibleTableCellInterface *self) {
  return self->isSelected();
}

//  QList<QAccessibleInterface *>
//      QAccessibleTableCellInterface::columnHeaderCells() const
extern "C" Q_DECL_EXPORT
QList<QAccessibleInterface *> *ritual_ZNK29QAccessibleTableCellInterface17columnHeaderCellsEv(
    const QAccessibleTableCellInterface *self) {
  return new QList<QAccessibleInterface *>(self->columnHeaderCells());
}

//  QList<QAccessibleInterface *>
//      QAccessibleTableCellInterface::rowHeaderCells() const
extern "C" Q_DECL_EXPORT
QList<QAccessibleInterface *> *ritual_ZNK29QAccessibleTableCellInterface14rowHeaderCellsEv(
    const QAccessibleTableCellInterface *self) {
  return new QList<QAccessibleInterface *>(self->rowHeaderCells());
}

//  int QAccessibleTableCellInterface::columnIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK29QAccessibleTableCellInterface11columnIndexEv(
    const QAccessibleTableCellInterface *self) {
  return self->columnIndex();
}

//  int QAccessibleTableCellInterface::rowIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK29QAccessibleTableCellInterface8rowIndexEv(
    const QAccessibleTableCellInterface *self) {
  return self->rowIndex();
}

//  int QAccessibleTableCellInterface::columnExtent() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK29QAccessibleTableCellInterface12columnExtentEv(
    const QAccessibleTableCellInterface *self) {
  return self->columnExtent();
}

//  int QAccessibleTableCellInterface::rowExtent() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK29QAccessibleTableCellInterface9rowExtentEv(
    const QAccessibleTableCellInterface *self) {
  return self->rowExtent();
}

//  QAccessibleInterface *QAccessibleTableCellInterface::table() const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_ZNK29QAccessibleTableCellInterface5tableEv(
    const QAccessibleTableCellInterface *self) {
  return self->table();
}

//  a Python function taken by a CuteQAccessibleTableCellInterface, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccessibleTableCellInterface(
    QAccessibleTableCellInterface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccessibleTableCellInterface *>(self)->take(key, call);
}

#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(accessibility)

//  QAccessibleTableCellInterface::QAccessibleTableCellInterface()
extern "C" Q_DECL_EXPORT
QAccessibleTableCellInterface *ritual_ZN29QAccessibleTableCellInterfaceC1Ev() {
  return new CuteQAccessibleTableCellInterface();
}

#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(accessibility)

//  the QMetaType of QAccessibleTableCellInterface, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleTableCellInterface() {
  return new QMetaType(QMetaType::fromType<QAccessibleTableCellInterface>());
}

#endif  // QT_CONFIG(accessibility)
