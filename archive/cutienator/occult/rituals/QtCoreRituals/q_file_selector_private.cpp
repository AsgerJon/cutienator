//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qfileselector_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/qfileselector.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qfileselector_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qchar.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QFileSelectorPrivate that Python can take functions over in. Every QFileSelectorPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQFileSelectorPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQFileSelectorPrivate : public QFileSelectorPrivate {
public:
  using QFileSelectorPrivate::QFileSelectorPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQFileSelectorPrivateCall0 cuteCall = reinterpret_cast<CuteQFileSelectorPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QFileSelector *QFileSelectorPrivate::q_func()
extern "C" Q_DECL_EXPORT
QFileSelector *ritual_ZN20QFileSelectorPrivate6q_funcEv(
    QFileSelectorPrivate *self) {
  return self->q_func();
}

//  const QFileSelector *QFileSelectorPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QFileSelector *ritual_ZNK20QFileSelectorPrivate6q_funcEv(
    const QFileSelectorPrivate *self) {
  return self->q_func();
}

//  void QFileSelectorPrivate::updateSelectors()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QFileSelectorPrivate15updateSelectorsEv() {
  QFileSelectorPrivate::updateSelectors();
}

//  QStringList QFileSelectorPrivate::platformSelectors()
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN20QFileSelectorPrivate17platformSelectorsEv() {
  return new QList<QString>(QFileSelectorPrivate::platformSelectors());
}

//  void QFileSelectorPrivate::addStatics(const QStringList &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QFileSelectorPrivate10addStaticsERK5QListI7QStringE(
    const QList<QString> *a0) {
  QFileSelectorPrivate::addStatics(*a0);
}

//  qsizetype QFileSelectorPrivate::removeStatics(const QStringList &a0)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN20QFileSelectorPrivate13removeStaticsERK5QListI7QStringE(
    const QList<QString> *a0) {
  return QFileSelectorPrivate::removeStatics(*a0);
}

//  QString QFileSelectorPrivate::selectionHelper(const QString &path, const
//      QString &fileName, const QStringList &selectors, QChar indicator)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20QFileSelectorPrivate15selectionHelperERK7QStringS2_RK5QListIS0_E5QChar(
    const QString *path,
    const QString *fileName,
    const QList<QString> *selectors,
    const QChar *indicator) {
  return new QString(
      QFileSelectorPrivate::selectionHelper(
          *path,
          *fileName,
          *selectors,
          *indicator));
}

//  QFileSelectorPrivate::QFileSelectorPrivate()
extern "C" Q_DECL_EXPORT
QFileSelectorPrivate *ritual_ZN20QFileSelectorPrivateC1Ev() {
  return new CuteQFileSelectorPrivate();
}

//  QString QFileSelectorPrivate::select(const QString &filePath) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK20QFileSelectorPrivate6selectERK7QString(
    const QFileSelectorPrivate *self,
    const QString *filePath) {
  return new QString(self->select(*filePath));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QStringList QFileSelectorPrivate::extras
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_20QFileSelectorPrivate6extras(
    QFileSelectorPrivate *self) {
  return &self->extras;
}

//  writes the data member QStringList QFileSelectorPrivate::extras
extern "C" Q_DECL_EXPORT
void ritual_set_20QFileSelectorPrivate6extras(
    QFileSelectorPrivate *self,
    const QList<QString> *value) {
  self->extras = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQFileSelectorPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QFileSelectorPrivate(
    QFileSelectorPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQFileSelectorPrivate *>(self)->take(key, call);
}

//  the QMetaType of QFileSelectorPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFileSelectorPrivate() {
  return new QMetaType(QMetaType::fromType<QFileSelectorPrivate>());
}
