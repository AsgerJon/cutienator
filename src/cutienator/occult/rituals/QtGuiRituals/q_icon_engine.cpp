//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qiconengine.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qiconengine.h>
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#include <QtGui/qpixmap.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QIconEngine that Python can take functions over in. Every QIconEngine
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQIconEngineCall0)(const void *, QPainter *, const QRect *, int, int, int *);
typedef const QSize * (*CuteQIconEngineCall1)(const void *, const QSize *, int, int, int *);
typedef const QPixmap * (*CuteQIconEngineCall2)(const void *, const QSize *, int, int, int *);
typedef void (*CuteQIconEngineCall3)(const void *, const QPixmap *, int, int, int *);
typedef void (*CuteQIconEngineCall4)(const void *, const QString *, const QSize *, int, int, int *);
typedef QString * (*CuteQIconEngineCall5)(const void *, int *);
typedef void * (*CuteQIconEngineCall6)(const void *, int *);
typedef bool (*CuteQIconEngineCall7)(const void *, QDataStream *, int *);
typedef bool (*CuteQIconEngineCall8)(const void *, QDataStream *, int *);
typedef QString * (*CuteQIconEngineCall9)(const void *, int *);
typedef bool (*CuteQIconEngineCall10)(const void *, int *);
typedef const QPixmap * (*CuteQIconEngineCall11)(const void *, const QSize *, int, int, qreal, int *);
typedef void (*CuteQIconEngineCall12)(const void *, int, void *, int *);
class CuteQIconEngine : public QIconEngine {
public:
  using QIconEngine::QIconEngine;
  CuteQIconEngine(const QIconEngine & other) : QIconEngine(other) {}
  void *taken[13] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN11QIconEngine5paintEP8QPainterRK5QRectN5QIcon4ModeENS5_5StateE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QIconEngine10actualSizeERK5QSizeN5QIcon4ModeENS3_5StateE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QIconEngine6pixmapERK5QSizeN5QIcon4ModeENS3_5StateE")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QIconEngine9addPixmapERK7QPixmapN5QIcon4ModeENS3_5StateE")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QIconEngine7addFileERK7QStringRK5QSizeN5QIcon4ModeENS6_5StateE")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QIconEngine3keyEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QIconEngine5cloneEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QIconEngine4readER11QDataStream")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QIconEngine5writeER11QDataStream")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QIconEngine8iconNameEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QIconEngine6isNullEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QIconEngine12scaledPixmapERK5QSizeN5QIcon4ModeENS3_5StateEd")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QIconEngine12virtual_hookEiPv")) {
      taken[12] = call;
      return true;
    }
    return false;
  }

  //  void QIconEngine::paint(QPainter *painter, const QRect &rect,
  //      QIcon::Mode mode, QIcon::State state)
  void paint(
      QPainter *painter,
      const QRect &rect,
      QIcon::Mode mode,
      QIcon::State state) override {
    if (taken[0]) {
      int handled = 0;
      CuteQIconEngineCall0 call = reinterpret_cast<CuteQIconEngineCall0>(taken[0]);
      call(this, painter, &rect, static_cast<int>(mode), static_cast<int>(state), &handled);
      if (handled) return;
    }
  }

  //  QSize QIconEngine::actualSize(const QSize &size, QIcon::Mode mode,
  //      QIcon::State state)
  QSize actualSize(
      const QSize &size,
      QIcon::Mode mode,
      QIcon::State state) override {
    if (taken[1]) {
      int handled = 0;
      CuteQIconEngineCall1 call = reinterpret_cast<CuteQIconEngineCall1>(taken[1]);
      const QSize * given = call(this, &size, static_cast<int>(mode), static_cast<int>(state), &handled);
      if (handled && given) return *given;
    }
    return QIconEngine::actualSize(size, mode, state);
  }

  //  QPixmap QIconEngine::pixmap(const QSize &size, QIcon::Mode mode,
  //      QIcon::State state)
  QPixmap pixmap(
      const QSize &size,
      QIcon::Mode mode,
      QIcon::State state) override {
    if (taken[2]) {
      int handled = 0;
      CuteQIconEngineCall2 call = reinterpret_cast<CuteQIconEngineCall2>(taken[2]);
      const QPixmap * given = call(this, &size, static_cast<int>(mode), static_cast<int>(state), &handled);
      if (handled && given) return *given;
    }
    return QIconEngine::pixmap(size, mode, state);
  }

  //  void QIconEngine::addPixmap(const QPixmap &pixmap, QIcon::Mode mode,
  //      QIcon::State state)
  void addPixmap(
      const QPixmap &pixmap,
      QIcon::Mode mode,
      QIcon::State state) override {
    if (taken[3]) {
      int handled = 0;
      CuteQIconEngineCall3 call = reinterpret_cast<CuteQIconEngineCall3>(taken[3]);
      call(this, &pixmap, static_cast<int>(mode), static_cast<int>(state), &handled);
      if (handled) return;
    }
    QIconEngine::addPixmap(pixmap, mode, state);
  }

  //  void QIconEngine::addFile(const QString &fileName, const QSize &size,
  //      QIcon::Mode mode, QIcon::State state)
  void addFile(
      const QString &fileName,
      const QSize &size,
      QIcon::Mode mode,
      QIcon::State state) override {
    if (taken[4]) {
      int handled = 0;
      CuteQIconEngineCall4 call = reinterpret_cast<CuteQIconEngineCall4>(taken[4]);
      call(this, &fileName, &size, static_cast<int>(mode), static_cast<int>(state), &handled);
      if (handled) return;
    }
    QIconEngine::addFile(fileName, size, mode, state);
  }

  //  QString QIconEngine::key() const
  QString key() const override {
    if (taken[5]) {
      int handled = 0;
      CuteQIconEngineCall5 call = reinterpret_cast<CuteQIconEngineCall5>(taken[5]);
      QString * given = call(this, &handled);
      if (handled && given) {
        QString back(*given);
        delete given;
        return back;
      }
    }
    return QIconEngine::key();
  }

  //  QIconEngine *QIconEngine::clone() const
  QIconEngine *clone() const override {
    if (taken[6]) {
      int handled = 0;
      CuteQIconEngineCall6 call = reinterpret_cast<CuteQIconEngineCall6>(taken[6]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QIconEngine *>(given);
    }
    return nullptr;
  }

  //  bool QIconEngine::read(QDataStream &in)
  bool read(QDataStream &in) override {
    if (taken[7]) {
      int handled = 0;
      CuteQIconEngineCall7 call = reinterpret_cast<CuteQIconEngineCall7>(taken[7]);
      bool given = call(this, &in, &handled);
      if (handled) return given;
    }
    return QIconEngine::read(in);
  }

  //  bool QIconEngine::write(QDataStream &out) const
  bool write(QDataStream &out) const override {
    if (taken[8]) {
      int handled = 0;
      CuteQIconEngineCall8 call = reinterpret_cast<CuteQIconEngineCall8>(taken[8]);
      bool given = call(this, &out, &handled);
      if (handled) return given;
    }
    return QIconEngine::write(out);
  }

  //  QString QIconEngine::iconName()
  QString iconName() override {
    if (taken[9]) {
      int handled = 0;
      CuteQIconEngineCall9 call = reinterpret_cast<CuteQIconEngineCall9>(taken[9]);
      QString * given = call(this, &handled);
      if (handled && given) {
        QString back(*given);
        delete given;
        return back;
      }
    }
    return QIconEngine::iconName();
  }

  //  bool QIconEngine::isNull()
  bool isNull() override {
    if (taken[10]) {
      int handled = 0;
      CuteQIconEngineCall10 call = reinterpret_cast<CuteQIconEngineCall10>(taken[10]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QIconEngine::isNull();
  }

  //  QPixmap QIconEngine::scaledPixmap(const QSize &size, QIcon::Mode
  //      mode, QIcon::State state, qreal scale)
  QPixmap scaledPixmap(
      const QSize &size,
      QIcon::Mode mode,
      QIcon::State state,
      qreal scale) override {
    if (taken[11]) {
      int handled = 0;
      CuteQIconEngineCall11 call = reinterpret_cast<CuteQIconEngineCall11>(taken[11]);
      const QPixmap * given = call(this, &size, static_cast<int>(mode), static_cast<int>(state), scale, &handled);
      if (handled && given) return *given;
    }
    return QIconEngine::scaledPixmap(size, mode, state, scale);
  }

  //  void QIconEngine::virtual_hook(int id, void *data)
  void virtual_hook(int id, void *data) override {
    if (taken[12]) {
      int handled = 0;
      CuteQIconEngineCall12 call = reinterpret_cast<CuteQIconEngineCall12>(taken[12]);
      call(this, id, data, &handled);
      if (handled) return;
    }
    QIconEngine::virtual_hook(id, data);
  }
};

//  QIconEngine::QIconEngine()
extern "C" Q_DECL_EXPORT
QIconEngine *ritual_ZN11QIconEngineC1Ev() {
  return new CuteQIconEngine();
}

//  QIconEngine::~QIconEngine()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QIconEngineD1Ev(QIconEngine *self) {
  delete self;
}

//  void QIconEngine::paint(QPainter *painter, const QRect &rect, QIcon::Mode
//      mode, QIcon::State state)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QIconEngine5paintEP8QPainterRK5QRectN5QIcon4ModeENS5_5StateE(
    QIconEngine *self,
    QPainter *painter,
    const QRect *rect,
    QIcon::Mode mode,
    QIcon::State state) {
  self->paint(painter, *rect, mode, state);
}

//  QSize QIconEngine::actualSize(const QSize &size, QIcon::Mode mode,
//      QIcon::State state)
extern "C" Q_DECL_EXPORT
QSize *ritual_ZN11QIconEngine10actualSizeERK5QSizeN5QIcon4ModeENS3_5StateE(
    QIconEngine *self,
    const QSize *size,
    QIcon::Mode mode,
    QIcon::State state) {
  return new QSize(self->actualSize(*size, mode, state));
}

//  QPixmap QIconEngine::pixmap(const QSize &size, QIcon::Mode mode,
//      QIcon::State state)
extern "C" Q_DECL_EXPORT
QPixmap *ritual_ZN11QIconEngine6pixmapERK5QSizeN5QIcon4ModeENS3_5StateE(
    QIconEngine *self,
    const QSize *size,
    QIcon::Mode mode,
    QIcon::State state) {
  return new QPixmap(self->pixmap(*size, mode, state));
}

//  void QIconEngine::addPixmap(const QPixmap &pixmap, QIcon::Mode mode,
//      QIcon::State state)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QIconEngine9addPixmapERK7QPixmapN5QIcon4ModeENS3_5StateE(
    QIconEngine *self,
    const QPixmap *pixmap,
    QIcon::Mode mode,
    QIcon::State state) {
  self->addPixmap(*pixmap, mode, state);
}

//  void QIconEngine::addFile(const QString &fileName, const QSize &size,
//      QIcon::Mode mode, QIcon::State state)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QIconEngine7addFileERK7QStringRK5QSizeN5QIcon4ModeENS6_5StateE(
    QIconEngine *self,
    const QString *fileName,
    const QSize *size,
    QIcon::Mode mode,
    QIcon::State state) {
  self->addFile(*fileName, *size, mode, state);
}

//  QString QIconEngine::key() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QIconEngine3keyEv(const QIconEngine *self) {
  return new QString(self->key());
}

//  QIconEngine *QIconEngine::clone() const
extern "C" Q_DECL_EXPORT
QIconEngine *ritual_ZNK11QIconEngine5cloneEv(const QIconEngine *self) {
  return self->clone();
}

//  bool QIconEngine::read(QDataStream &in)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QIconEngine4readER11QDataStream(
    QIconEngine *self,
    QDataStream *in) {
  return self->read(*in);
}

//  bool QIconEngine::write(QDataStream &out) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QIconEngine5writeER11QDataStream(
    const QIconEngine *self,
    QDataStream *out) {
  return self->write(*out);
}

//  QList<QSize> QIconEngine::availableSizes(QIcon::Mode mode, QIcon::State
//      state)
extern "C" Q_DECL_EXPORT
QList<QSize> *ritual_ZN11QIconEngine14availableSizesEN5QIcon4ModeENS0_5StateE(
    QIconEngine *self,
    QIcon::Mode mode,
    QIcon::State state) {
  return new QList<QSize>(self->availableSizes(mode, state));
}

//  QString QIconEngine::iconName()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11QIconEngine8iconNameEv(QIconEngine *self) {
  return new QString(self->iconName());
}

//  bool QIconEngine::isNull()
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QIconEngine6isNullEv(QIconEngine *self) {
  return self->isNull();
}

//  QPixmap QIconEngine::scaledPixmap(const QSize &size, QIcon::Mode mode,
//      QIcon::State state, qreal scale)
extern "C" Q_DECL_EXPORT
QPixmap *ritual_ZN11QIconEngine12scaledPixmapERK5QSizeN5QIcon4ModeENS3_5StateEd(
    QIconEngine *self,
    const QSize *size,
    QIcon::Mode mode,
    QIcon::State state,
    qreal scale) {
  return new QPixmap(self->scaledPixmap(*size, mode, state, scale));
}

//  void QIconEngine::virtual_hook(int id, void *data)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QIconEngine12virtual_hookEiPv(
    QIconEngine *self,
    int id,
    void *data) {
  self->virtual_hook(id, data);
}

//  QIconEngine::QIconEngine(const QIconEngine &other)
extern "C" Q_DECL_EXPORT
QIconEngine *ritual_ZN11QIconEngineC1ERKS_(const QIconEngine *other) {
  return new CuteQIconEngine(*other);
}

//  a Python function taken by a CuteQIconEngine, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QIconEngine(
    QIconEngine *self,
    const char *key,
    void *call) {
  return static_cast<CuteQIconEngine *>(self)->take(key, call);
}

//  QSize QIconEngine::actualSize(const QSize &size, QIcon::Mode mode,
//      QIcon::State state)
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZN11QIconEngine10actualSizeERK5QSizeN5QIcon4ModeENS3_5StateE(
    QIconEngine *self,
    const QSize *size,
    QIcon::Mode mode,
    QIcon::State state) {
  return new QSize(self->QIconEngine::actualSize(*size, mode, state));
}

//  QPixmap QIconEngine::pixmap(const QSize &size, QIcon::Mode mode,
//      QIcon::State state)
extern "C" Q_DECL_EXPORT
QPixmap *ritual_own_ZN11QIconEngine6pixmapERK5QSizeN5QIcon4ModeENS3_5StateE(
    QIconEngine *self,
    const QSize *size,
    QIcon::Mode mode,
    QIcon::State state) {
  return new QPixmap(self->QIconEngine::pixmap(*size, mode, state));
}

//  void QIconEngine::addPixmap(const QPixmap &pixmap, QIcon::Mode mode,
//      QIcon::State state)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QIconEngine9addPixmapERK7QPixmapN5QIcon4ModeENS3_5StateE(
    QIconEngine *self,
    const QPixmap *pixmap,
    QIcon::Mode mode,
    QIcon::State state) {
  self->QIconEngine::addPixmap(*pixmap, mode, state);
}

//  void QIconEngine::addFile(const QString &fileName, const QSize &size,
//      QIcon::Mode mode, QIcon::State state)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QIconEngine7addFileERK7QStringRK5QSizeN5QIcon4ModeENS6_5StateE(
    QIconEngine *self,
    const QString *fileName,
    const QSize *size,
    QIcon::Mode mode,
    QIcon::State state) {
  self->QIconEngine::addFile(*fileName, *size, mode, state);
}

//  QString QIconEngine::key() const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK11QIconEngine3keyEv(const QIconEngine *self) {
  return new QString(self->QIconEngine::key());
}

//  QString QIconEngine::iconName()
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZN11QIconEngine8iconNameEv(QIconEngine *self) {
  return new QString(self->QIconEngine::iconName());
}

//  bool QIconEngine::isNull()
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN11QIconEngine6isNullEv(QIconEngine *self) {
  return self->QIconEngine::isNull();
}

//  QPixmap QIconEngine::scaledPixmap(const QSize &size, QIcon::Mode mode,
//      QIcon::State state, qreal scale)
extern "C" Q_DECL_EXPORT
QPixmap *ritual_own_ZN11QIconEngine12scaledPixmapERK5QSizeN5QIcon4ModeENS3_5StateEd(
    QIconEngine *self,
    const QSize *size,
    QIcon::Mode mode,
    QIcon::State state,
    qreal scale) {
  return new QPixmap(
      self->QIconEngine::scaledPixmap(
          *size,
          mode,
          state,
          scale));
}

//  void QIconEngine::virtual_hook(int id, void *data)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QIconEngine12virtual_hookEiPv(
    QIconEngine *self,
    int id,
    void *data) {
  self->QIconEngine::virtual_hook(id, data);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  bool QIconEngine::read(QDataStream &in)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN11QIconEngine4readER11QDataStream(
    QIconEngine *self,
    QDataStream *in) {
  return self->QIconEngine::read(*in);
}

//  bool QIconEngine::write(QDataStream &out) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK11QIconEngine5writeER11QDataStream(
    const QIconEngine *self,
    QDataStream *out) {
  return self->QIconEngine::write(*out);
}
