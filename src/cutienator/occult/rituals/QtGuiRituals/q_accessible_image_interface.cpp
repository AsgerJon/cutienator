//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qaccessible.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(accessibility)
#include <QtGui/qaccessible.h>
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qpoint.h>
#include <cstring>

//  A QAccessibleImageInterface that Python can take functions over in. Every QAccessibleImageInterface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleImageInterfaceCall0)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QSize * (*CuteQAccessibleImageInterfaceCall1)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QPoint * (*CuteQAccessibleImageInterfaceCall2)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
class CuteQAccessibleImageInterface : public QAccessibleImageInterface {
public:
  using QAccessibleImageInterface::QAccessibleImageInterface;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK25QAccessibleImageInterface16imageDescriptionEv")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK25QAccessibleImageInterface9imageSizeEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK25QAccessibleImageInterface13imagePositionEv")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    return false;
  }

#if QT_CONFIG(accessibility)
  //  QString QAccessibleImageInterface::imageDescription() const
  QString imageDescription() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQAccessibleImageInterfaceCall0 call = reinterpret_cast<CuteQAccessibleImageInterfaceCall0>(taken[0]);
      QString * given = call(this, &handled);
      if (handled && given) {
        QString back(*given);
        delete given;
        return back;
      }
    }
    return {};
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QSize QAccessibleImageInterface::imageSize() const
  QSize imageSize() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQAccessibleImageInterfaceCall1 call = reinterpret_cast<CuteQAccessibleImageInterfaceCall1>(taken[1]);
      const QSize * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return {};
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QPoint QAccessibleImageInterface::imagePosition() const
  QPoint imagePosition() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQAccessibleImageInterfaceCall2 call = reinterpret_cast<CuteQAccessibleImageInterfaceCall2>(taken[2]);
      const QPoint * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return {};
  }
#endif  // QT_CONFIG(accessibility)
};

//  QAccessibleImageInterface::QAccessibleImageInterface()
extern "C" Q_DECL_EXPORT
QAccessibleImageInterface *ritual_ZN25QAccessibleImageInterfaceC1Ev() {
  return new CuteQAccessibleImageInterface();
}

//  QAccessibleImageInterface::~QAccessibleImageInterface()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QAccessibleImageInterfaceD1Ev(
    QAccessibleImageInterface *self) {
  delete self;
}

//  QString QAccessibleImageInterface::imageDescription() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK25QAccessibleImageInterface16imageDescriptionEv(
    const QAccessibleImageInterface *self) {
  return new QString(self->imageDescription());
}

//  QSize QAccessibleImageInterface::imageSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK25QAccessibleImageInterface9imageSizeEv(
    const QAccessibleImageInterface *self) {
  return new QSize(self->imageSize());
}

//  QPoint QAccessibleImageInterface::imagePosition() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK25QAccessibleImageInterface13imagePositionEv(
    const QAccessibleImageInterface *self) {
  return new QPoint(self->imagePosition());
}

//  a Python function taken by a CuteQAccessibleImageInterface, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccessibleImageInterface(
    QAccessibleImageInterface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccessibleImageInterface *>(self)->take(key, call);
}

#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(accessibility)

//  the QMetaType of QAccessibleImageInterface, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleImageInterface() {
  return new QMetaType(QMetaType::fromType<QAccessibleImageInterface>());
}

#endif  // QT_CONFIG(accessibility)
