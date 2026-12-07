//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qevent.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qevent.h>
#include <QtCore/qstring.h>
#include <QtCore/qurl.h>
#include <cstring>

//  A QFileOpenEvent that Python can take functions over in. Every QFileOpenEvent
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void * (*CuteQFileOpenEventCall0)(const void *, int *);
typedef void (*CuteQFileOpenEventCall1)(const void *, bool, int *);
class CuteQFileOpenEvent : public QFileOpenEvent {
public:
  using QFileOpenEvent::QFileOpenEvent;
  CuteQFileOpenEvent(const QFileOpenEvent & other) : QFileOpenEvent(other) {}
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK6QEvent5cloneEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN6QEvent11setAcceptedEb")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  QFileOpenEvent *QFileOpenEvent::clone() const
  QFileOpenEvent *clone() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQFileOpenEventCall0 call = reinterpret_cast<CuteQFileOpenEventCall0>(taken[0]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QFileOpenEvent *>(given);
    }
    return QFileOpenEvent::clone();
  }

  //  void QEvent::setAccepted(bool accepted)
  void setAccepted(bool accepted) override {
    if (taken[1]) {
      int handled = 0;
      CuteQFileOpenEventCall1 call = reinterpret_cast<CuteQFileOpenEventCall1>(taken[1]);
      call(this, accepted, &handled);
      if (handled) return;
    }
    QEvent::setAccepted(accepted);
  }
};

//  QFileOpenEvent::QFileOpenEvent(const QFileOpenEvent &a0)
extern "C" Q_DECL_EXPORT
QFileOpenEvent *ritual_ZN14QFileOpenEventC1ERKS_(const QFileOpenEvent *a0) {
  return new CuteQFileOpenEvent(*a0);
}

//  QFileOpenEvent &QFileOpenEvent::operator=(const QFileOpenEvent &other)
extern "C" Q_DECL_EXPORT
QFileOpenEvent *ritual_ZN14QFileOpenEventaSERKS_(
    QFileOpenEvent *self,
    const QFileOpenEvent *other) {
  return &(self->operator=(*other));
}

//  QFileOpenEvent *QFileOpenEvent::clone() const
extern "C" Q_DECL_EXPORT
QFileOpenEvent *ritual_ZNK14QFileOpenEvent5cloneEv(
    const QFileOpenEvent *self) {
  return self->clone();
}

//  QFileOpenEvent::~QFileOpenEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QFileOpenEventD1Ev(QFileOpenEvent *self) {
  delete self;
}

//  QFileOpenEvent::QFileOpenEvent(const QString &file)
extern "C" Q_DECL_EXPORT
QFileOpenEvent *ritual_ZN14QFileOpenEventC1ERK7QString(const QString *file) {
  return new CuteQFileOpenEvent(*file);
}

//  QFileOpenEvent::QFileOpenEvent(const QUrl &url)
extern "C" Q_DECL_EXPORT
QFileOpenEvent *ritual_ZN14QFileOpenEventC1ERK4QUrl(const QUrl *url) {
  return new CuteQFileOpenEvent(*url);
}

//  QString QFileOpenEvent::file() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QFileOpenEvent4fileEv(const QFileOpenEvent *self) {
  return new QString(self->file());
}

//  QUrl QFileOpenEvent::url() const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK14QFileOpenEvent3urlEv(const QFileOpenEvent *self) {
  return new QUrl(self->url());
}

#if QT_DEPRECATED_SINCE(6, 6)
//  bool QFileOpenEvent::openFile(QFile &file, QIODevice::OpenMode flags)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QFileOpenEvent8openFileER5QFile6QFlagsIN13QIODeviceBase12OpenModeFlagEE(
    const QFileOpenEvent *self,
    QFile *file,
    int flags) {
  return self->openFile(
      *file,
      QFlags<QIODeviceBase::OpenModeFlag>::fromInt(flags));
}
#endif  // QT_DEPRECATED_SINCE(6, 6)

//  a Python function taken by a CuteQFileOpenEvent, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QFileOpenEvent(
    QFileOpenEvent *self,
    const char *key,
    void *call) {
  return static_cast<CuteQFileOpenEvent *>(self)->take(key, call);
}

//  QFileOpenEvent *QFileOpenEvent::clone() const
extern "C" Q_DECL_EXPORT
QFileOpenEvent *ritual_own_ZNK14QFileOpenEvent5cloneEv(
    const QFileOpenEvent *self) {
  return self->QFileOpenEvent::clone();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString QFileOpenEvent::m_file
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QFileOpenEvent6m_file(QFileOpenEvent *self) {
  return new QString(self->m_file);
}

//  writes the data member QString QFileOpenEvent::m_file
extern "C" Q_DECL_EXPORT
void ritual_set_14QFileOpenEvent6m_file(
    QFileOpenEvent *self,
    const QString *value) {
  self->m_file = *value;
}

//  reads the data member QUrl QFileOpenEvent::m_url
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_14QFileOpenEvent5m_url(QFileOpenEvent *self) {
  return &self->m_url;
}

//  writes the data member QUrl QFileOpenEvent::m_url
extern "C" Q_DECL_EXPORT
void ritual_set_14QFileOpenEvent5m_url(
    QFileOpenEvent *self,
    const QUrl *value) {
  self->m_url = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QFileOpenEvent, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFileOpenEvent() {
  return new QMetaType(QMetaType::fromType<QFileOpenEvent>());
}
