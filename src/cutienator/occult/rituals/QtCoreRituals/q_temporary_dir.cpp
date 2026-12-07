//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qtemporarydir.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#if QT_CONFIG(temporaryfile)
#include <QtCore/qtemporarydir.h>
#include <QtCore/qstring.h>

//  QTemporaryDir::QTemporaryDir()
extern "C" Q_DECL_EXPORT
QTemporaryDir *ritual_ZN13QTemporaryDirC1Ev() {
  return new QTemporaryDir();
}

//  QTemporaryDir::QTemporaryDir(const QString &templateName)
extern "C" Q_DECL_EXPORT
QTemporaryDir *ritual_ZN13QTemporaryDirC1ERK7QString(
    const QString *templateName) {
  return new QTemporaryDir(*templateName);
}

//  QTemporaryDir::QTemporaryDir(QTemporaryDir &&other)
extern "C" Q_DECL_EXPORT
QTemporaryDir *ritual_ZN13QTemporaryDirC1EOS_(QTemporaryDir *other) {
  return new QTemporaryDir(std::move(*other));
}

//  QTemporaryDir &QTemporaryDir::operator=(QTemporaryDir &&other)
extern "C" Q_DECL_EXPORT
QTemporaryDir *ritual_ZN13QTemporaryDiraSEOS_(
    QTemporaryDir *self,
    QTemporaryDir *other) {
  return &(self->operator=(std::move(*other)));
}

//  QTemporaryDir::~QTemporaryDir()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QTemporaryDirD1Ev(QTemporaryDir *self) {
  delete self;
}

//  void QTemporaryDir::swap(QTemporaryDir &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QTemporaryDir4swapERS_(
    QTemporaryDir *self,
    QTemporaryDir *other) {
  self->swap(*other);
}

//  bool QTemporaryDir::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QTemporaryDir7isValidEv(const QTemporaryDir *self) {
  return self->isValid();
}

//  QString QTemporaryDir::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QTemporaryDir11errorStringEv(
    const QTemporaryDir *self) {
  return new QString(self->errorString());
}

//  bool QTemporaryDir::autoRemove() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QTemporaryDir10autoRemoveEv(const QTemporaryDir *self) {
  return self->autoRemove();
}

//  void QTemporaryDir::setAutoRemove(bool b)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QTemporaryDir13setAutoRemoveEb(QTemporaryDir *self, bool b) {
  self->setAutoRemove(b);
}

//  bool QTemporaryDir::remove()
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QTemporaryDir6removeEv(QTemporaryDir *self) {
  return self->remove();
}

//  QString QTemporaryDir::path() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QTemporaryDir4pathEv(const QTemporaryDir *self) {
  return new QString(self->path());
}

//  QString QTemporaryDir::filePath(const QString &fileName) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QTemporaryDir8filePathERK7QString(
    const QTemporaryDir *self,
    const QString *fileName) {
  return new QString(self->filePath(*fileName));
}

#endif  // QT_CONFIG(temporaryfile)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(temporaryfile)

//  reads the data member QTemporaryDirPrivate * QTemporaryDir::d_ptr
extern "C" Q_DECL_EXPORT
QTemporaryDirPrivate *ritual_get_13QTemporaryDir5d_ptr(QTemporaryDir *self) {
  return self->d_ptr;
}

//  writes the data member QTemporaryDirPrivate * QTemporaryDir::d_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_13QTemporaryDir5d_ptr(
    QTemporaryDir *self,
    QTemporaryDirPrivate *value) {
  self->d_ptr = value;
}

#endif  // QT_CONFIG(temporaryfile)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(temporaryfile)

//  the QMetaType of QTemporaryDir, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTemporaryDir() {
  return new QMetaType(QMetaType::fromType<QTemporaryDir>());
}

#endif  // QT_CONFIG(temporaryfile)
