//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qaccessible.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(accessibility)
#include <QtGui/qaccessible.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QAccessibleSelectionInterface that Python can take functions over in. Every QAccessibleSelectionInterface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleSelectionInterfaceCall0)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QList<QAccessibleInterface *> * (*CuteQAccessibleSelectionInterfaceCall1)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void * (*CuteQAccessibleSelectionInterfaceCall2)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef bool (*CuteQAccessibleSelectionInterfaceCall3)(const void *, QAccessibleInterface *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef bool (*CuteQAccessibleSelectionInterfaceCall4)(const void *, QAccessibleInterface *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef bool (*CuteQAccessibleSelectionInterfaceCall5)(const void *, QAccessibleInterface *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef bool (*CuteQAccessibleSelectionInterfaceCall6)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef bool (*CuteQAccessibleSelectionInterfaceCall7)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
class CuteQAccessibleSelectionInterface : public QAccessibleSelectionInterface {
public:
  using QAccessibleSelectionInterface::QAccessibleSelectionInterface;
  void *taken[8] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK29QAccessibleSelectionInterface17selectedItemCountEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK29QAccessibleSelectionInterface13selectedItemsEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK29QAccessibleSelectionInterface12selectedItemEi")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK29QAccessibleSelectionInterface10isSelectedEP20QAccessibleInterface")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN29QAccessibleSelectionInterface6selectEP20QAccessibleInterface")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN29QAccessibleSelectionInterface8unselectEP20QAccessibleInterface")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN29QAccessibleSelectionInterface9selectAllEv")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN29QAccessibleSelectionInterface5clearEv")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    return false;
  }

#if QT_CONFIG(accessibility)
  //  int QAccessibleSelectionInterface::selectedItemCount() const
  int selectedItemCount() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAccessibleSelectionInterfaceCall0 cuteCall = reinterpret_cast<CuteQAccessibleSelectionInterfaceCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QList<QAccessibleInterface *>
  //      QAccessibleSelectionInterface::selectedItems() const
  QList<QAccessibleInterface *> selectedItems() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAccessibleSelectionInterfaceCall1 cuteCall = reinterpret_cast<CuteQAccessibleSelectionInterfaceCall1>(taken[1]);
      const QList<QAccessibleInterface *> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return {};
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessibleInterface *QAccessibleSelectionInterface::selectedItem(int
  //      selectionIndex) const
  QAccessibleInterface *selectedItem(int selectionIndex) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAccessibleSelectionInterfaceCall2 cuteCall = reinterpret_cast<CuteQAccessibleSelectionInterfaceCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, selectionIndex, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessibleInterface *>(cuteGiven);
    }
    return QAccessibleSelectionInterface::selectedItem(selectionIndex);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  bool QAccessibleSelectionInterface::isSelected(QAccessibleInterface
  //      *childItem) const
  bool isSelected(QAccessibleInterface *childItem) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAccessibleSelectionInterfaceCall3 cuteCall = reinterpret_cast<CuteQAccessibleSelectionInterfaceCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, childItem, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAccessibleSelectionInterface::isSelected(childItem);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  bool QAccessibleSelectionInterface::select(QAccessibleInterface
  //      *childItem)
  bool select(QAccessibleInterface *childItem) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAccessibleSelectionInterfaceCall4 cuteCall = reinterpret_cast<CuteQAccessibleSelectionInterfaceCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, childItem, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  bool QAccessibleSelectionInterface::unselect(QAccessibleInterface
  //      *childItem)
  bool unselect(QAccessibleInterface *childItem) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAccessibleSelectionInterfaceCall5 cuteCall = reinterpret_cast<CuteQAccessibleSelectionInterfaceCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, childItem, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  bool QAccessibleSelectionInterface::selectAll()
  bool selectAll() override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAccessibleSelectionInterfaceCall6 cuteCall = reinterpret_cast<CuteQAccessibleSelectionInterfaceCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  bool QAccessibleSelectionInterface::clear()
  bool clear() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAccessibleSelectionInterfaceCall7 cuteCall = reinterpret_cast<CuteQAccessibleSelectionInterfaceCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }
#endif  // QT_CONFIG(accessibility)
};

//  QAccessibleSelectionInterface::~QAccessibleSelectionInterface()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QAccessibleSelectionInterfaceD1Ev(
    QAccessibleSelectionInterface *self) {
  delete self;
}

//  int QAccessibleSelectionInterface::selectedItemCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK29QAccessibleSelectionInterface17selectedItemCountEv(
    const QAccessibleSelectionInterface *self) {
  return self->selectedItemCount();
}

//  QList<QAccessibleInterface *>
//      QAccessibleSelectionInterface::selectedItems() const
extern "C" Q_DECL_EXPORT
QList<QAccessibleInterface *> *ritual_ZNK29QAccessibleSelectionInterface13selectedItemsEv(
    const QAccessibleSelectionInterface *self) {
  return new QList<QAccessibleInterface *>(self->selectedItems());
}

//  QAccessibleInterface *QAccessibleSelectionInterface::selectedItem(int
//      selectionIndex) const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_ZNK29QAccessibleSelectionInterface12selectedItemEi(
    const QAccessibleSelectionInterface *self,
    int selectionIndex) {
  return self->selectedItem(selectionIndex);
}

//  bool QAccessibleSelectionInterface::isSelected(QAccessibleInterface
//      *childItem) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK29QAccessibleSelectionInterface10isSelectedEP20QAccessibleInterface(
    const QAccessibleSelectionInterface *self,
    QAccessibleInterface *childItem) {
  return self->isSelected(childItem);
}

//  bool QAccessibleSelectionInterface::select(QAccessibleInterface
//      *childItem)
extern "C" Q_DECL_EXPORT
bool ritual_ZN29QAccessibleSelectionInterface6selectEP20QAccessibleInterface(
    QAccessibleSelectionInterface *self,
    QAccessibleInterface *childItem) {
  return self->select(childItem);
}

//  bool QAccessibleSelectionInterface::unselect(QAccessibleInterface
//      *childItem)
extern "C" Q_DECL_EXPORT
bool ritual_ZN29QAccessibleSelectionInterface8unselectEP20QAccessibleInterface(
    QAccessibleSelectionInterface *self,
    QAccessibleInterface *childItem) {
  return self->unselect(childItem);
}

//  bool QAccessibleSelectionInterface::selectAll()
extern "C" Q_DECL_EXPORT
bool ritual_ZN29QAccessibleSelectionInterface9selectAllEv(
    QAccessibleSelectionInterface *self) {
  return self->selectAll();
}

//  bool QAccessibleSelectionInterface::clear()
extern "C" Q_DECL_EXPORT
bool ritual_ZN29QAccessibleSelectionInterface5clearEv(
    QAccessibleSelectionInterface *self) {
  return self->clear();
}

//  a Python function taken by a CuteQAccessibleSelectionInterface, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccessibleSelectionInterface(
    QAccessibleSelectionInterface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccessibleSelectionInterface *>(self)->take(key, call);
}

//  QAccessibleInterface *QAccessibleSelectionInterface::selectedItem(int
//      selectionIndex) const
extern "C" Q_DECL_EXPORT
QAccessibleInterface *ritual_own_ZNK29QAccessibleSelectionInterface12selectedItemEi(
    const QAccessibleSelectionInterface *self,
    int selectionIndex) {
  return self->QAccessibleSelectionInterface::selectedItem(selectionIndex);
}

//  bool QAccessibleSelectionInterface::isSelected(QAccessibleInterface
//      *childItem) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK29QAccessibleSelectionInterface10isSelectedEP20QAccessibleInterface(
    const QAccessibleSelectionInterface *self,
    QAccessibleInterface *childItem) {
  return self->QAccessibleSelectionInterface::isSelected(childItem);
}

#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(accessibility)

//  QAccessibleSelectionInterface::QAccessibleSelectionInterface()
extern "C" Q_DECL_EXPORT
QAccessibleSelectionInterface *ritual_ZN29QAccessibleSelectionInterfaceC1Ev() {
  return new CuteQAccessibleSelectionInterface();
}

#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(accessibility)

//  the QMetaType of QAccessibleSelectionInterface, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleSelectionInterface() {
  return new QMetaType(QMetaType::fromType<QAccessibleSelectionInterface>());
}

#endif  // QT_CONFIG(accessibility)
