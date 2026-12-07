//  Written by dev_tooling.RitualGenerator from the records of
//  QtConcurrent/qtconcurrentiteratekernel.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtConcurrent/qtconcurrent_global.h>
#if !defined(QT_NO_CONCURRENT) || defined(Q_QDOC)
#include <QtConcurrent/qtconcurrentiteratekernel.h>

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

//  bool QtConcurrent::BlockSizeManager::blockSizeMaxed()
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QtConcurrent16BlockSizeManager14blockSizeMaxedEv(
    QtConcurrent::BlockSizeManager *self) {
  return self->blockSizeMaxed();
}

#endif  // !defined(QT_NO_CONCURRENT) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_CONCURRENT) || defined(Q_QDOC)
#include <QtConcurrent/qtconcurrentmedian.h>

//  reads the data member const int
//      QtConcurrent::BlockSizeManager::maxBlockSize
extern "C" Q_DECL_EXPORT
int ritual_get_12QtConcurrent16BlockSizeManager12maxBlockSize(
    QtConcurrent::BlockSizeManager *self) {
  return self->maxBlockSize;
}

//  reads the data member qint64 QtConcurrent::BlockSizeManager::beforeUser
extern "C" Q_DECL_EXPORT
qint64 ritual_get_12QtConcurrent16BlockSizeManager10beforeUser(
    QtConcurrent::BlockSizeManager *self) {
  return self->beforeUser;
}

//  writes the data member qint64 QtConcurrent::BlockSizeManager::beforeUser
extern "C" Q_DECL_EXPORT
void ritual_set_12QtConcurrent16BlockSizeManager10beforeUser(
    QtConcurrent::BlockSizeManager *self,
    qint64 value) {
  self->beforeUser = value;
}

//  reads the data member qint64 QtConcurrent::BlockSizeManager::afterUser
extern "C" Q_DECL_EXPORT
qint64 ritual_get_12QtConcurrent16BlockSizeManager9afterUser(
    QtConcurrent::BlockSizeManager *self) {
  return self->afterUser;
}

//  writes the data member qint64 QtConcurrent::BlockSizeManager::afterUser
extern "C" Q_DECL_EXPORT
void ritual_set_12QtConcurrent16BlockSizeManager9afterUser(
    QtConcurrent::BlockSizeManager *self,
    qint64 value) {
  self->afterUser = value;
}

//  reads the data member Median
//      QtConcurrent::BlockSizeManager::controlPartElapsed
extern "C" Q_DECL_EXPORT
QtConcurrent::Median *ritual_get_12QtConcurrent16BlockSizeManager18controlPartElapsed(
    QtConcurrent::BlockSizeManager *self) {
  return &self->controlPartElapsed;
}

//  writes the data member Median
//      QtConcurrent::BlockSizeManager::controlPartElapsed
extern "C" Q_DECL_EXPORT
void ritual_set_12QtConcurrent16BlockSizeManager18controlPartElapsed(
    QtConcurrent::BlockSizeManager *self,
    const QtConcurrent::Median *value) {
  self->controlPartElapsed = *value;
}

//  reads the data member Median
//      QtConcurrent::BlockSizeManager::userPartElapsed
extern "C" Q_DECL_EXPORT
QtConcurrent::Median *ritual_get_12QtConcurrent16BlockSizeManager15userPartElapsed(
    QtConcurrent::BlockSizeManager *self) {
  return &self->userPartElapsed;
}

//  writes the data member Median
//      QtConcurrent::BlockSizeManager::userPartElapsed
extern "C" Q_DECL_EXPORT
void ritual_set_12QtConcurrent16BlockSizeManager15userPartElapsed(
    QtConcurrent::BlockSizeManager *self,
    const QtConcurrent::Median *value) {
  self->userPartElapsed = *value;
}

//  reads the data member int QtConcurrent::BlockSizeManager::m_blockSize
extern "C" Q_DECL_EXPORT
int ritual_get_12QtConcurrent16BlockSizeManager11m_blockSize(
    QtConcurrent::BlockSizeManager *self) {
  return self->m_blockSize;
}

//  writes the data member int QtConcurrent::BlockSizeManager::m_blockSize
extern "C" Q_DECL_EXPORT
void ritual_set_12QtConcurrent16BlockSizeManager11m_blockSize(
    QtConcurrent::BlockSizeManager *self,
    int value) {
  self->m_blockSize = value;
}

#endif  // !defined(QT_NO_CONCURRENT) || defined(Q_QDOC)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_CONCURRENT) || defined(Q_QDOC)

//  the QMetaType of QtConcurrent::BlockSizeManager, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtConcurrent_BlockSizeManager() {
  return new QMetaType(QMetaType::fromType<QtConcurrent::BlockSizeManager>());
}

#endif  // !defined(QT_NO_CONCURRENT) || defined(Q_QDOC)
