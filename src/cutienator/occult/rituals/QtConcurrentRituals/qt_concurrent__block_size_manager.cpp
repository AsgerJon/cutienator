//  Written by dev_tooling.RitualGenerator from the records of
//  QtConcurrent/qtconcurrentiteratekernel.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtConcurrent/qtconcurrent_global.h>
#if !defined(QT_NO_CONCURRENT) || defined(Q_QDOC)
#include <QtConcurrent/qtconcurrentiteratekernel.h>
#include <QtCore/qmetatype.h>

//  QtConcurrent::BlockSizeManager::BlockSizeManager(QThreadPool *pool, int
//      iterationCount)
extern "C" Q_DECL_EXPORT
QtConcurrent::BlockSizeManager *ritual_ZN12QtConcurrent16BlockSizeManagerC1EP11QThreadPooli(
    QThreadPool *pool,
    int iterationCount) {
  return new QtConcurrent::BlockSizeManager(pool, iterationCount);
}

//  void QtConcurrent::BlockSizeManager::timeBeforeUser()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QtConcurrent16BlockSizeManager14timeBeforeUserEv(
    QtConcurrent::BlockSizeManager *self) {
  self->timeBeforeUser();
}

//  void QtConcurrent::BlockSizeManager::timeAfterUser()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QtConcurrent16BlockSizeManager13timeAfterUserEv(
    QtConcurrent::BlockSizeManager *self) {
  self->timeAfterUser();
}

//  int QtConcurrent::BlockSizeManager::blockSize()
extern "C" Q_DECL_EXPORT
int ritual_ZN12QtConcurrent16BlockSizeManager9blockSizeEv(
    QtConcurrent::BlockSizeManager *self) {
  return self->blockSize();
}

//  the QMetaType of QtConcurrent::BlockSizeManager, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtConcurrent_BlockSizeManager() {
  return new QMetaType(QMetaType::fromType<QtConcurrent::BlockSizeManager>());
}

#endif  // !defined(QT_NO_CONCURRENT) || defined(Q_QDOC)
