//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qtasktree.h, Qt 6.12.0. Changes made here are lost.
#include <QtTaskTree/qtasktree.h>

//  void QtTaskTree::QTaskTreeTaskAdapter::operator()(QTaskTree *task,
//      QTaskInterface *iface) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK10QtTaskTree20QTaskTreeTaskAdapterclEPNS_9QTaskTreeEPNS_14QTaskInterfaceE(
    const QtTaskTree::QTaskTreeTaskAdapter *self,
    QtTaskTree::QTaskTree *task,
    QtTaskTree::QTaskInterface *iface) {
  self->operator()(task, iface);
}

//  QtTaskTree::QTaskTreeTaskAdapter::~QTaskTreeTaskAdapter()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree20QTaskTreeTaskAdapterD1Ev(
    QtTaskTree::QTaskTreeTaskAdapter *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QtTaskTree::QTaskTreeTaskAdapter::QTaskTreeTaskAdapter()
extern "C" Q_DECL_EXPORT
QtTaskTree::QTaskTreeTaskAdapter *ritual_ZN10QtTaskTree20QTaskTreeTaskAdapterC1Ev() {
  return new QtTaskTree::QTaskTreeTaskAdapter();
}

//  QtTaskTree::QTaskTreeTaskAdapter::QTaskTreeTaskAdapter(const
//      QtTaskTree::QTaskTreeTaskAdapter &other)
extern "C" Q_DECL_EXPORT
QtTaskTree::QTaskTreeTaskAdapter *ritual_ZN10QtTaskTree20QTaskTreeTaskAdapterC1ERKS0_(
    const QtTaskTree::QTaskTreeTaskAdapter *other) {
  return new QtTaskTree::QTaskTreeTaskAdapter(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QtTaskTree::QTaskTreeTaskAdapter, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtTaskTree_QTaskTreeTaskAdapter() {
  return new QMetaType(QMetaType::fromType<QtTaskTree::QTaskTreeTaskAdapter>());
}
