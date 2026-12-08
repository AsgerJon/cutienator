//  Written by dev_tooling.RitualGenerator from the records of
//  QtTaskTree/qprocesstask.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtTaskTree/qttasktreeglobal.h>
#if (QT_CONFIG(process)) || (!QT_CONFIG(process))
#if QT_CONFIG(process)
#include <QtTaskTree/qprocesstask.h>
#include <QtCore/qmetatype.h>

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

//  QtTaskTree::QProcessTaskDeleter::~QProcessTaskDeleter()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QtTaskTree19QProcessTaskDeleterD1Ev(
    QtTaskTree::QProcessTaskDeleter *self) {
  delete self;
}

//  the QMetaType of QtTaskTree::QProcessTaskDeleter, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtTaskTree_QProcessTaskDeleter() {
  return new QMetaType(QMetaType::fromType<QtTaskTree::QProcessTaskDeleter>());
}

#endif  // QT_CONFIG(process)
#endif  // (QT_CONFIG(process)) || (!QT_CONFIG(process))
