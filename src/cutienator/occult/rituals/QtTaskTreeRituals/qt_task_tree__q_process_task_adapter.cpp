//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qprocesstask.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtTaskTree/qttasktreeglobal.h>
#if (QT_CONFIG(process)) || (!QT_CONFIG(process))
#if QT_CONFIG(process)
#include <QtTaskTree/qprocesstask.h>

//  void QtTaskTree::QProcessTaskAdapter::operator()(QProcess *task,
//      QTaskInterface *iface) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK10QtTaskTree19QProcessTaskAdapterclEP8QProcessPNS_14QTaskInterfaceE(
    const QtTaskTree::QProcessTaskAdapter *self,
    QProcess *task,
    QtTaskTree::QTaskInterface *iface) {
  self->operator()(task, iface);
}

//  QtTaskTree::QProcessTaskAdapter::~QProcessTaskAdapter()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree19QProcessTaskAdapterD1Ev(
    QtTaskTree::QProcessTaskAdapter *self) {
  delete self;
}

#endif  // QT_CONFIG(process)
#endif  // (QT_CONFIG(process)) || (!QT_CONFIG(process))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(process)) || (!QT_CONFIG(process))
#if QT_CONFIG(process)

//  QtTaskTree::QProcessTaskAdapter::QProcessTaskAdapter()
extern "C" Q_DECL_EXPORT
QtTaskTree::QProcessTaskAdapter *ritual_ZN10QtTaskTree19QProcessTaskAdapterC1Ev() {
  return new QtTaskTree::QProcessTaskAdapter();
}

//  QtTaskTree::QProcessTaskAdapter::QProcessTaskAdapter(const
//      QtTaskTree::QProcessTaskAdapter &other)
extern "C" Q_DECL_EXPORT
QtTaskTree::QProcessTaskAdapter *ritual_ZN10QtTaskTree19QProcessTaskAdapterC1ERKS0_(
    const QtTaskTree::QProcessTaskAdapter *other) {
  return new QtTaskTree::QProcessTaskAdapter(*other);
}

#endif  // QT_CONFIG(process)
#endif  // (QT_CONFIG(process)) || (!QT_CONFIG(process))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if (QT_CONFIG(process)) || (!QT_CONFIG(process))
#if QT_CONFIG(process)

//  the QMetaType of QtTaskTree::QProcessTaskAdapter, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtTaskTree_QProcessTaskAdapter() {
  return new QMetaType(QMetaType::fromType<QtTaskTree::QProcessTaskAdapter>());
}

#endif  // QT_CONFIG(process)
#endif  // (QT_CONFIG(process)) || (!QT_CONFIG(process))
