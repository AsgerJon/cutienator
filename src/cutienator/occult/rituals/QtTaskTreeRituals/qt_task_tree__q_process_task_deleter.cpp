//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qprocesstask.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtTaskTree/qttasktreeglobal.h>
#if (QT_CONFIG(process)) || (!QT_CONFIG(process))
#if QT_CONFIG(process)
#include <QtTaskTree/qprocesstask.h>

//  void QtTaskTree::QProcessTaskDeleter::syncAll()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree19QProcessTaskDeleter7syncAllEv() {
  QtTaskTree::QProcessTaskDeleter::syncAll();
}

//  void QtTaskTree::QProcessTaskDeleter::operator()(QProcess *process) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK10QtTaskTree19QProcessTaskDeleterclEP8QProcess(
    const QtTaskTree::QProcessTaskDeleter *self,
    QProcess *process) {
  self->operator()(process);
}

//  QtTaskTree::QProcessTaskDeleter::~QProcessTaskDeleter()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree19QProcessTaskDeleterD1Ev(
    QtTaskTree::QProcessTaskDeleter *self) {
  delete self;
}

#endif  // QT_CONFIG(process)
#endif  // (QT_CONFIG(process)) || (!QT_CONFIG(process))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(process)) || (!QT_CONFIG(process))
#if QT_CONFIG(process)

//  QtTaskTree::QProcessTaskDeleter::QProcessTaskDeleter()
extern "C" Q_DECL_EXPORT
QtTaskTree::QProcessTaskDeleter *ritual_ZN10QtTaskTree19QProcessTaskDeleterC1Ev() {
  return new QtTaskTree::QProcessTaskDeleter();
}

//  QtTaskTree::QProcessTaskDeleter::QProcessTaskDeleter(const
//      QtTaskTree::QProcessTaskDeleter &other)
extern "C" Q_DECL_EXPORT
QtTaskTree::QProcessTaskDeleter *ritual_ZN10QtTaskTree19QProcessTaskDeleterC1ERKS0_(
    const QtTaskTree::QProcessTaskDeleter *other) {
  return new QtTaskTree::QProcessTaskDeleter(*other);
}

#endif  // QT_CONFIG(process)
#endif  // (QT_CONFIG(process)) || (!QT_CONFIG(process))
