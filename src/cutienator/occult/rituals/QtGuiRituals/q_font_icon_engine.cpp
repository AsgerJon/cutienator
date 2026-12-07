//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qfonticonengine_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_ICON)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qfonticonengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qfont.h>
#include <QtCore/qsize.h>
#include <QtGui/qpixmap.h>
#include <QtCore/qrect.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on QFontIconEngine may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQFontIconEngine : QFontIconEngine {
  using QFontIconEngine::string;
  using QFontIconEngine::glyph;
};

//  A QFontIconEngine that Python can take functions over in. Every QFontIconEngine
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_ICON)
typedef QString * (*CuteQFontIconEngineCall0)(const void *, int *);
#endif  // !defined(QT_NO_ICON)
#if !defined(QT_NO_ICON)
typedef bool (*CuteQFontIconEngineCall1)(const void *, int *);
#endif  // !defined(QT_NO_ICON)
#if !defined(QT_NO_ICON)
typedef QString * (*CuteQFontIconEngineCall2)(const void *, int *);
#endif  // !defined(QT_NO_ICON)
#if !defined(QT_NO_ICON)
typedef void * (*CuteQFontIconEngineCall3)(const void *, int *);
#endif  // !defined(QT_NO_ICON)
#if !defined(QT_NO_ICON)
typedef const QList<QSize> * (*CuteQFontIconEngineCall4)(const void *, int, int, int *);
#endif  // !defined(QT_NO_ICON)
#if !defined(QT_NO_ICON)
typedef const QSize * (*CuteQFontIconEngineCall5)(const void *, const QSize *, int, int, int *);
#endif  // !defined(QT_NO_ICON)
#if !defined(QT_NO_ICON)
typedef const QPixmap * (*CuteQFontIconEngineCall6)(const void *, const QSize *, int, int, int *);
#endif  // !defined(QT_NO_ICON)
#if !defined(QT_NO_ICON)
typedef const QPixmap * (*CuteQFontIconEngineCall7)(const void *, const QSize *, int, int, qreal, int *);
#endif  // !defined(QT_NO_ICON)
#if !defined(QT_NO_ICON)
typedef void (*CuteQFontIconEngineCall8)(const void *, QPainter *, const QRect *, int, int, int *);
#endif  // !defined(QT_NO_ICON)
#if !defined(QT_NO_ICON)
typedef QString * (*CuteQFontIconEngineCall9)(const void *, int *);
#endif  // !defined(QT_NO_ICON)
#if !defined(QT_NO_ICON)
typedef glyph_t (*CuteQFontIconEngineCall10)(const void *, int *);
#endif  // !defined(QT_NO_ICON)
typedef void (*CuteQFontIconEngineCall11)(const void *, const QPixmap *, int, int, int *);
typedef void (*CuteQFontIconEngineCall12)(const void *, const QString *, const QSize *, int, int, int *);
typedef bool (*CuteQFontIconEngineCall13)(const void *, QDataStream *, int *);
typedef bool (*CuteQFontIconEngineCall14)(const void *, QDataStream *, int *);
typedef void (*CuteQFontIconEngineCall15)(const void *, int, void *, int *);
class CuteQFontIconEngine : public QFontIconEngine {
public:
  using QFontIconEngine::QFontIconEngine;
  CuteQFontIconEngine(const QFontIconEngine & other) : QFontIconEngine(other) {}
  void *taken[16] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_ICON)
    if (!std::strcmp(key, "_ZN11QIconEngine8iconNameEv")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_ICON)
#if !defined(QT_NO_ICON)
    if (!std::strcmp(key, "_ZN11QIconEngine6isNullEv")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_ICON)
#if !defined(QT_NO_ICON)
    if (!std::strcmp(key, "_ZNK11QIconEngine3keyEv")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_ICON)
#if !defined(QT_NO_ICON)
    if (!std::strcmp(key, "_ZNK11QIconEngine5cloneEv")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_ICON)
#if !defined(QT_NO_ICON)
    if (!std::strcmp(key, "_ZN11QIconEngine14availableSizesEN5QIcon4ModeENS0_5StateE")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_ICON)
#if !defined(QT_NO_ICON)
    if (!std::strcmp(key, "_ZN11QIconEngine10actualSizeERK5QSizeN5QIcon4ModeENS3_5StateE")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_ICON)
#if !defined(QT_NO_ICON)
    if (!std::strcmp(key, "_ZN11QIconEngine6pixmapERK5QSizeN5QIcon4ModeENS3_5StateE")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_ICON)
#if !defined(QT_NO_ICON)
    if (!std::strcmp(key, "_ZN11QIconEngine12scaledPixmapERK5QSizeN5QIcon4ModeENS3_5StateEd")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_ICON)
#if !defined(QT_NO_ICON)
    if (!std::strcmp(key, "_ZN11QIconEngine5paintEP8QPainterRK5QRectN5QIcon4ModeENS5_5StateE")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_ICON)
#if !defined(QT_NO_ICON)
    if (!std::strcmp(key, "_ZNK15QFontIconEngine6stringEv")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_ICON)
#if !defined(QT_NO_ICON)
    if (!std::strcmp(key, "_ZNK15QFontIconEngine5glyphEv")) {
      taken[10] = call;
      return true;
    }
#endif  // !defined(QT_NO_ICON)
    if (!std::strcmp(key, "_ZN11QIconEngine9addPixmapERK7QPixmapN5QIcon4ModeENS3_5StateE")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QIconEngine7addFileERK7QStringRK5QSizeN5QIcon4ModeENS6_5StateE")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QIconEngine4readER11QDataStream")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK11QIconEngine5writeER11QDataStream")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN11QIconEngine12virtual_hookEiPv")) {
      taken[15] = call;
      return true;
    }
    return false;
  }

#if !defined(QT_NO_ICON)
  //  QString QFontIconEngine::iconName()
  QString iconName() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQFontIconEngineCall0 cuteCall = reinterpret_cast<CuteQFontIconEngineCall0>(taken[0]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QFontIconEngine::iconName();
  }
#endif  // !defined(QT_NO_ICON)

#if !defined(QT_NO_ICON)
  //  bool QFontIconEngine::isNull()
  bool isNull() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQFontIconEngineCall1 cuteCall = reinterpret_cast<CuteQFontIconEngineCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontIconEngine::isNull();
  }
#endif  // !defined(QT_NO_ICON)

#if !defined(QT_NO_ICON)
  //  QString QFontIconEngine::key() const
  QString key() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQFontIconEngineCall2 cuteCall = reinterpret_cast<CuteQFontIconEngineCall2>(taken[2]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QFontIconEngine::key();
  }
#endif  // !defined(QT_NO_ICON)

#if !defined(QT_NO_ICON)
  //  QIconEngine *QFontIconEngine::clone() const
  QIconEngine *clone() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQFontIconEngineCall3 cuteCall = reinterpret_cast<CuteQFontIconEngineCall3>(taken[3]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QIconEngine *>(cuteGiven);
    }
    return QFontIconEngine::clone();
  }
#endif  // !defined(QT_NO_ICON)

#if !defined(QT_NO_ICON)
  //  QList<QSize> QFontIconEngine::availableSizes(QIcon::Mode a0,
  //      QIcon::State a1)
  QList<QSize> availableSizes(QIcon::Mode a0, QIcon::State a1) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQFontIconEngineCall4 cuteCall = reinterpret_cast<CuteQFontIconEngineCall4>(taken[4]);
      const QList<QSize> * cuteGiven = cuteCall(this, static_cast<int>(a0), static_cast<int>(a1), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontIconEngine::availableSizes(a0, a1);
  }
#endif  // !defined(QT_NO_ICON)

#if !defined(QT_NO_ICON)
  //  QSize QFontIconEngine::actualSize(const QSize &size, QIcon::Mode
  //      mode, QIcon::State state)
  QSize actualSize(
      const QSize &size,
      QIcon::Mode mode,
      QIcon::State state) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQFontIconEngineCall5 cuteCall = reinterpret_cast<CuteQFontIconEngineCall5>(taken[5]);
      const QSize * cuteGiven = cuteCall(this, &size, static_cast<int>(mode), static_cast<int>(state), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontIconEngine::actualSize(size, mode, state);
  }
#endif  // !defined(QT_NO_ICON)

#if !defined(QT_NO_ICON)
  //  QPixmap QFontIconEngine::pixmap(const QSize &size, QIcon::Mode mode,
  //      QIcon::State state)
  QPixmap pixmap(
      const QSize &size,
      QIcon::Mode mode,
      QIcon::State state) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQFontIconEngineCall6 cuteCall = reinterpret_cast<CuteQFontIconEngineCall6>(taken[6]);
      const QPixmap * cuteGiven = cuteCall(this, &size, static_cast<int>(mode), static_cast<int>(state), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontIconEngine::pixmap(size, mode, state);
  }
#endif  // !defined(QT_NO_ICON)

#if !defined(QT_NO_ICON)
  //  QPixmap QFontIconEngine::scaledPixmap(const QSize &size, QIcon::Mode
  //      mode, QIcon::State state, qreal scale)
  QPixmap scaledPixmap(
      const QSize &size,
      QIcon::Mode mode,
      QIcon::State state,
      qreal scale) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQFontIconEngineCall7 cuteCall = reinterpret_cast<CuteQFontIconEngineCall7>(taken[7]);
      const QPixmap * cuteGiven = cuteCall(this, &size, static_cast<int>(mode), static_cast<int>(state), scale, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QFontIconEngine::scaledPixmap(size, mode, state, scale);
  }
#endif  // !defined(QT_NO_ICON)

#if !defined(QT_NO_ICON)
  //  void QFontIconEngine::paint(QPainter *painter, const QRect &rect,
  //      QIcon::Mode mode, QIcon::State state)
  void paint(
      QPainter *painter,
      const QRect &rect,
      QIcon::Mode mode,
      QIcon::State state) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQFontIconEngineCall8 cuteCall = reinterpret_cast<CuteQFontIconEngineCall8>(taken[8]);
      cuteCall(this, painter, &rect, static_cast<int>(mode), static_cast<int>(state), &cuteHandled);
      if (cuteHandled) return;
    }
    QFontIconEngine::paint(painter, rect, mode, state);
  }
#endif  // !defined(QT_NO_ICON)

#if !defined(QT_NO_ICON)
  //  QString QFontIconEngine::string() const
  QString string() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQFontIconEngineCall9 cuteCall = reinterpret_cast<CuteQFontIconEngineCall9>(taken[9]);
      QString * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QFontIconEngine::string();
  }
#endif  // !defined(QT_NO_ICON)

#if !defined(QT_NO_ICON)
  //  glyph_t QFontIconEngine::glyph() const
  glyph_t glyph() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQFontIconEngineCall10 cuteCall = reinterpret_cast<CuteQFontIconEngineCall10>(taken[10]);
      glyph_t cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QFontIconEngine::glyph();
  }
#endif  // !defined(QT_NO_ICON)

  //  void QIconEngine::addPixmap(const QPixmap &pixmap, QIcon::Mode mode,
  //      QIcon::State state)
  void addPixmap(
      const QPixmap &pixmap,
      QIcon::Mode mode,
      QIcon::State state) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQFontIconEngineCall11 cuteCall = reinterpret_cast<CuteQFontIconEngineCall11>(taken[11]);
      cuteCall(this, &pixmap, static_cast<int>(mode), static_cast<int>(state), &cuteHandled);
      if (cuteHandled) return;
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
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQFontIconEngineCall12 cuteCall = reinterpret_cast<CuteQFontIconEngineCall12>(taken[12]);
      cuteCall(this, &fileName, &size, static_cast<int>(mode), static_cast<int>(state), &cuteHandled);
      if (cuteHandled) return;
    }
    QIconEngine::addFile(fileName, size, mode, state);
  }

  //  bool QIconEngine::read(QDataStream &in)
  bool read(QDataStream &in) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQFontIconEngineCall13 cuteCall = reinterpret_cast<CuteQFontIconEngineCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, &in, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIconEngine::read(in);
  }

  //  bool QIconEngine::write(QDataStream &out) const
  bool write(QDataStream &out) const override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQFontIconEngineCall14 cuteCall = reinterpret_cast<CuteQFontIconEngineCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, &out, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QIconEngine::write(out);
  }

  //  void QIconEngine::virtual_hook(int id, void *data)
  void virtual_hook(int id, void *data) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQFontIconEngineCall15 cuteCall = reinterpret_cast<CuteQFontIconEngineCall15>(taken[15]);
      cuteCall(this, id, data, &cuteHandled);
      if (cuteHandled) return;
    }
    QIconEngine::virtual_hook(id, data);
  }
};

//  QFontIconEngine::QFontIconEngine(const QString &iconName, const QFont
//      &font)
extern "C" Q_DECL_EXPORT
QFontIconEngine *ritual_ZN15QFontIconEngineC1ERK7QStringRK5QFont(
    const QString *iconName,
    const QFont *font) {
  return new CuteQFontIconEngine(*iconName, *font);
}

//  QFontIconEngine::~QFontIconEngine()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QFontIconEngineD1Ev(QFontIconEngine *self) {
  delete self;
}

//  QString QFontIconEngine::iconName()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QFontIconEngine8iconNameEv(QFontIconEngine *self) {
  return new QString(self->iconName());
}

//  bool QFontIconEngine::isNull()
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QFontIconEngine6isNullEv(QFontIconEngine *self) {
  return self->isNull();
}

//  QString QFontIconEngine::key() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QFontIconEngine3keyEv(const QFontIconEngine *self) {
  return new QString(self->key());
}

//  QIconEngine *QFontIconEngine::clone() const
extern "C" Q_DECL_EXPORT
QIconEngine *ritual_ZNK15QFontIconEngine5cloneEv(
    const QFontIconEngine *self) {
  return self->clone();
}

//  QList<QSize> QFontIconEngine::availableSizes(QIcon::Mode a0, QIcon::State
//      a1)
extern "C" Q_DECL_EXPORT
QList<QSize> *ritual_ZN15QFontIconEngine14availableSizesEN5QIcon4ModeENS0_5StateE(
    QFontIconEngine *self,
    QIcon::Mode a0,
    QIcon::State a1) {
  return new QList<QSize>(self->availableSizes(a0, a1));
}

//  QSize QFontIconEngine::actualSize(const QSize &size, QIcon::Mode mode,
//      QIcon::State state)
extern "C" Q_DECL_EXPORT
QSize *ritual_ZN15QFontIconEngine10actualSizeERK5QSizeN5QIcon4ModeENS3_5StateE(
    QFontIconEngine *self,
    const QSize *size,
    QIcon::Mode mode,
    QIcon::State state) {
  return new QSize(self->actualSize(*size, mode, state));
}

//  QPixmap QFontIconEngine::pixmap(const QSize &size, QIcon::Mode mode,
//      QIcon::State state)
extern "C" Q_DECL_EXPORT
QPixmap *ritual_ZN15QFontIconEngine6pixmapERK5QSizeN5QIcon4ModeENS3_5StateE(
    QFontIconEngine *self,
    const QSize *size,
    QIcon::Mode mode,
    QIcon::State state) {
  return new QPixmap(self->pixmap(*size, mode, state));
}

//  QPixmap QFontIconEngine::scaledPixmap(const QSize &size, QIcon::Mode
//      mode, QIcon::State state, qreal scale)
extern "C" Q_DECL_EXPORT
QPixmap *ritual_ZN15QFontIconEngine12scaledPixmapERK5QSizeN5QIcon4ModeENS3_5StateEd(
    QFontIconEngine *self,
    const QSize *size,
    QIcon::Mode mode,
    QIcon::State state,
    qreal scale) {
  return new QPixmap(self->scaledPixmap(*size, mode, state, scale));
}

//  void QFontIconEngine::paint(QPainter *painter, const QRect &rect,
//      QIcon::Mode mode, QIcon::State state)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QFontIconEngine5paintEP8QPainterRK5QRectN5QIcon4ModeENS5_5StateE(
    QFontIconEngine *self,
    QPainter *painter,
    const QRect *rect,
    QIcon::Mode mode,
    QIcon::State state) {
  self->paint(painter, *rect, mode, state);
}

//  QString QFontIconEngine::string() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QFontIconEngine6stringEv(const QFontIconEngine *self) {
  return new QString(self->string());
}

//  glyph_t QFontIconEngine::glyph() const
extern "C" Q_DECL_EXPORT
glyph_t ritual_ZNK15QFontIconEngine5glyphEv(const QFontIconEngine *self) {
  return self->glyph();
}

//  quint64 QFontIconEngine::calculateCacheKey(QIcon::Mode mode, QIcon::State
//      state)
extern "C" Q_DECL_EXPORT
quint64 ritual_ZN15QFontIconEngine17calculateCacheKeyEN5QIcon4ModeENS0_5StateE(
    QIcon::Mode mode,
    QIcon::State state) {
  return QFontIconEngine::calculateCacheKey(mode, state);
}

//  a Python function taken by a CuteQFontIconEngine, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QFontIconEngine(
    QFontIconEngine *self,
    const char *key,
    void *call) {
  return static_cast<CuteQFontIconEngine *>(self)->take(key, call);
}

//  QString QFontIconEngine::iconName()
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZN15QFontIconEngine8iconNameEv(QFontIconEngine *self) {
  return new QString(self->QFontIconEngine::iconName());
}

//  bool QFontIconEngine::isNull()
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN15QFontIconEngine6isNullEv(QFontIconEngine *self) {
  return self->QFontIconEngine::isNull();
}

//  QString QFontIconEngine::key() const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK15QFontIconEngine3keyEv(const QFontIconEngine *self) {
  return new QString(self->QFontIconEngine::key());
}

//  QIconEngine *QFontIconEngine::clone() const
extern "C" Q_DECL_EXPORT
QIconEngine *ritual_own_ZNK15QFontIconEngine5cloneEv(
    const QFontIconEngine *self) {
  return self->QFontIconEngine::clone();
}

//  QSize QFontIconEngine::actualSize(const QSize &size, QIcon::Mode mode,
//      QIcon::State state)
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZN15QFontIconEngine10actualSizeERK5QSizeN5QIcon4ModeENS3_5StateE(
    QFontIconEngine *self,
    const QSize *size,
    QIcon::Mode mode,
    QIcon::State state) {
  return new QSize(self->QFontIconEngine::actualSize(*size, mode, state));
}

//  QPixmap QFontIconEngine::pixmap(const QSize &size, QIcon::Mode mode,
//      QIcon::State state)
extern "C" Q_DECL_EXPORT
QPixmap *ritual_own_ZN15QFontIconEngine6pixmapERK5QSizeN5QIcon4ModeENS3_5StateE(
    QFontIconEngine *self,
    const QSize *size,
    QIcon::Mode mode,
    QIcon::State state) {
  return new QPixmap(self->QFontIconEngine::pixmap(*size, mode, state));
}

//  QPixmap QFontIconEngine::scaledPixmap(const QSize &size, QIcon::Mode
//      mode, QIcon::State state, qreal scale)
extern "C" Q_DECL_EXPORT
QPixmap *ritual_own_ZN15QFontIconEngine12scaledPixmapERK5QSizeN5QIcon4ModeENS3_5StateEd(
    QFontIconEngine *self,
    const QSize *size,
    QIcon::Mode mode,
    QIcon::State state,
    qreal scale) {
  return new QPixmap(
      self->QFontIconEngine::scaledPixmap(
          *size,
          mode,
          state,
          scale));
}

//  void QFontIconEngine::paint(QPainter *painter, const QRect &rect,
//      QIcon::Mode mode, QIcon::State state)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN15QFontIconEngine5paintEP8QPainterRK5QRectN5QIcon4ModeENS5_5StateE(
    QFontIconEngine *self,
    QPainter *painter,
    const QRect *rect,
    QIcon::Mode mode,
    QIcon::State state) {
  self->QFontIconEngine::paint(painter, *rect, mode, state);
}

//  QString QFontIconEngine::string() const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK15QFontIconEngine6stringEv(
    const QFontIconEngine *self) {
  return new QString(
      static_cast<const OwnQFontIconEngine *>(self)->OwnQFontIconEngine::string());
}

//  glyph_t QFontIconEngine::glyph() const
extern "C" Q_DECL_EXPORT
glyph_t ritual_own_ZNK15QFontIconEngine5glyphEv(
    const QFontIconEngine *self) {
  return static_cast<const OwnQFontIconEngine *>(self)->OwnQFontIconEngine::glyph();
}

#endif  // !defined(QT_NO_ICON)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_ICON)

//  QFontIconEngine::QFontIconEngine(const QFontIconEngine &other)
extern "C" Q_DECL_EXPORT
QFontIconEngine *ritual_ZN15QFontIconEngineC1ERKS_(
    const QFontIconEngine *other) {
  return new CuteQFontIconEngine(*other);
}

//  reads the data member const QString QFontIconEngine::m_iconName
extern "C" Q_DECL_EXPORT
QString *ritual_get_15QFontIconEngine10m_iconName(QFontIconEngine *self) {
  return new QString(self->m_iconName);
}

//  reads the data member const QFont QFontIconEngine::m_iconFont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_15QFontIconEngine10m_iconFont(QFontIconEngine *self) {
  return new QFont(self->m_iconFont);
}

//  reads the data member QPixmap QFontIconEngine::m_pixmap
extern "C" Q_DECL_EXPORT
QPixmap *ritual_get_15QFontIconEngine8m_pixmap(QFontIconEngine *self) {
  return &self->m_pixmap;
}

//  writes the data member QPixmap QFontIconEngine::m_pixmap
extern "C" Q_DECL_EXPORT
void ritual_set_15QFontIconEngine8m_pixmap(
    QFontIconEngine *self,
    const QPixmap *value) {
  self->m_pixmap = *value;
}

//  reads the data member quint64 QFontIconEngine::m_pixmapCacheKey
extern "C" Q_DECL_EXPORT
quint64 ritual_get_15QFontIconEngine16m_pixmapCacheKey(
    QFontIconEngine *self) {
  return self->m_pixmapCacheKey;
}

//  writes the data member quint64 QFontIconEngine::m_pixmapCacheKey
extern "C" Q_DECL_EXPORT
void ritual_set_15QFontIconEngine16m_pixmapCacheKey(
    QFontIconEngine *self,
    quint64 value) {
  self->m_pixmapCacheKey = value;
}

//  reads the data member glyph_t QFontIconEngine::m_glyph
extern "C" Q_DECL_EXPORT
glyph_t ritual_get_15QFontIconEngine7m_glyph(QFontIconEngine *self) {
  return self->m_glyph;
}

//  writes the data member glyph_t QFontIconEngine::m_glyph
extern "C" Q_DECL_EXPORT
void ritual_set_15QFontIconEngine7m_glyph(
    QFontIconEngine *self,
    glyph_t value) {
  self->m_glyph = value;
}

#endif  // !defined(QT_NO_ICON)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_ICON)

//  QList<QSize> QFontIconEngine::availableSizes(QIcon::Mode a0, QIcon::State
//      a1)
extern "C" Q_DECL_EXPORT
QList<QSize> *ritual_own_ZN15QFontIconEngine14availableSizesEN5QIcon4ModeENS0_5StateE(
    QFontIconEngine *self,
    QIcon::Mode a0,
    QIcon::State a1) {
  return new QList<QSize>(self->QFontIconEngine::availableSizes(a0, a1));
}

#endif  // !defined(QT_NO_ICON)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_ICON)

//  the QMetaType of QFontIconEngine, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QFontIconEngine() {
  return new QMetaType(QMetaType::fromType<QFontIconEngine>());
}

#endif  // !defined(QT_NO_ICON)
