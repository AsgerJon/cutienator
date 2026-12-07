//  Written by dev_tooling.RitualGenerator from the records of
//  QtUiPlugin/customwidget.h, Qt 6.12.0. Changes made here are lost.
#include <QtUiPlugin/customwidget.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QDesignerCustomWidgetCollectionInterface that Python can take functions over in. Every QDesignerCustomWidgetCollectionInterface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QList<QDesignerCustomWidgetInterface *> * (*CuteQDesignerCustomWidgetCollectionInterfaceCall0)(const void *, int *);
class CuteQDesignerCustomWidgetCollectionInterface : public QDesignerCustomWidgetCollectionInterface {
public:
  using QDesignerCustomWidgetCollectionInterface::QDesignerCustomWidgetCollectionInterface;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK40QDesignerCustomWidgetCollectionInterface13customWidgetsEv")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  QList<QDesignerCustomWidgetInterface *>
  //      QDesignerCustomWidgetCollectionInterface::customWidgets() const
  QList<QDesignerCustomWidgetInterface *> customWidgets() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQDesignerCustomWidgetCollectionInterfaceCall0 cuteCall = reinterpret_cast<CuteQDesignerCustomWidgetCollectionInterfaceCall0>(taken[0]);
      const QList<QDesignerCustomWidgetInterface *> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return {};
  }
};

//  QDesignerCustomWidgetCollectionInterface::~QDesignerCustomWidgetCollectio
//      nInterface()
extern "C" Q_DECL_EXPORT
void ritual_ZN40QDesignerCustomWidgetCollectionInterfaceD1Ev(
    QDesignerCustomWidgetCollectionInterface *self) {
  delete self;
}

//  QList<QDesignerCustomWidgetInterface *>
//      QDesignerCustomWidgetCollectionInterface::customWidgets() const
extern "C" Q_DECL_EXPORT
QList<QDesignerCustomWidgetInterface *> *ritual_ZNK40QDesignerCustomWidgetCollectionInterface13customWidgetsEv(
    const QDesignerCustomWidgetCollectionInterface *self) {
  return new QList<QDesignerCustomWidgetInterface *>(self->customWidgets());
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  QDesignerCustomWidgetCollectionInterface::QDesignerCustomWidgetCollection
//      Interface()
extern "C" Q_DECL_EXPORT
QDesignerCustomWidgetCollectionInterface *ritual_ZN40QDesignerCustomWidgetCollectionInterfaceC1Ev() {
  return new CuteQDesignerCustomWidgetCollectionInterface();
}

//  a Python function taken by a
//      CuteQDesignerCustomWidgetCollectionInterface, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QDesignerCustomWidgetCollectionInterface(
    QDesignerCustomWidgetCollectionInterface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQDesignerCustomWidgetCollectionInterface *>(self)->take(key, call);
}

//  the QMetaType of QDesignerCustomWidgetCollectionInterface, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDesignerCustomWidgetCollectionInterface() {
  return new QMetaType(QMetaType::fromType<QDesignerCustomWidgetCollectionInterface>());
}
