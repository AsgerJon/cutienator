//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qstatictext_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qstatictext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>
#include <QtGui/qcolor.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qstatictext.h>
#include <QtGui/private/qstatictext_p.h>
#include <QtCore/qmath.h>
#include <QtGui/private/qtextengine_p.h>
#include <QtGui/private/qfontengine_p.h>
#include <QtGui/qabstracttextdocumentlayout.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from src/gui/text/qstatictext.cpp, line 398, as local:qstatictext.cpp:DrawTextItemRecorder
namespace {
class DrawTextItemRecorder: public QPaintEngine
    {
    public:
        DrawTextItemRecorder(bool untransformedCoordinates, bool useBackendOptimizations)
                : m_dirtyPen(false), m_useBackendOptimizations(useBackendOptimizations),
                  m_untransformedCoordinates(untransformedCoordinates), m_currentColor(0, 0, 0, 0)
        {
        }

        virtual void updateState(const QPaintEngineState &newState) override
        {
            if (newState.state() & QPaintEngine::DirtyPen
                && newState.pen().color() != m_currentColor) {
                m_dirtyPen = true;
                m_currentColor = newState.pen().color();
            }
        }

        virtual void drawTextItem(const QPointF &position, const QTextItem &textItem) override
        {
            const QTextItemInt &ti = static_cast<const QTextItemInt &>(textItem);

            QStaticTextItem currentItem;
            currentItem.setFontEngine(ti.fontEngine);
            currentItem.font = ti.font();
            currentItem.glyphOffset = m_glyphs.size(); // Store offset into glyph pool
            currentItem.positionOffset = m_glyphs.size(); // Offset into position pool
            currentItem.useBackendOptimizations = m_useBackendOptimizations;
            if (m_dirtyPen)
                currentItem.color = m_currentColor;

            QTransform matrix = m_untransformedCoordinates ? QTransform() : state->transform();
            matrix.translate(position.x(), position.y());

            QVarLengthArray<glyph_t> glyphs;
            QVarLengthArray<QFixedPoint> positions;
            ti.fontEngine->getGlyphPositions(ti.glyphs, matrix, ti.flags, glyphs, positions);

            int size = glyphs.size();
            Q_ASSERT(size == positions.size());
            currentItem.numGlyphs = size;

            m_glyphs.resize(m_glyphs.size() + size);
            m_positions.resize(m_glyphs.size());

            glyph_t *glyphsDestination = m_glyphs.data() + currentItem.glyphOffset;
            memcpy(glyphsDestination, glyphs.constData(), sizeof(glyph_t) * currentItem.numGlyphs);

            QFixedPoint *positionsDestination = m_positions.data() + currentItem.positionOffset;
            memcpy(positionsDestination, positions.constData(), sizeof(QFixedPoint) * currentItem.numGlyphs);

            m_items.append(currentItem);
        }

        virtual void drawPolygon(const QPointF *, int , PolygonDrawMode ) override
        {
            /* intentionally empty */
        }

        virtual bool begin(QPaintDevice *) override  { return true; }
        virtual bool end() override { return true; }
        virtual void drawPixmap(const QRectF &, const QPixmap &, const QRectF &) override {}
        virtual Type type() const override
        {
            return User;
        }

        QList<QStaticTextItem> items() const
        {
            return m_items;
        }

        QList<QFixedPoint> positions() const
        {
            return m_positions;
        }

        QList<glyph_t> glyphs() const
        {
            return m_glyphs;
        }

    private:
        QList<QStaticTextItem> m_items;
        QList<QFixedPoint> m_positions;
        QList<glyph_t> m_glyphs;

        bool m_dirtyPen;
        bool m_useBackendOptimizations;
        bool m_untransformedCoordinates;
        QColor m_currentColor;
    };
}  // namespace

//  from src/gui/text/qstatictext.cpp, line 369, as _ZN18QStaticTextPrivateC1Ev
inline QStaticTextPrivate::QStaticTextPrivate()
        : textWidth(-1.0), items(nullptr), itemCount(0), glyphPool(nullptr), positionPool(nullptr),
          needsRelayout(true), useBackendOptimizations(false), textFormat(Qt::AutoText),
          untransformedCoordinates(false)
{
}

//  from src/gui/text/qstatictext.cpp, line 376, as _ZN18QStaticTextPrivateC1ERKS_
inline QStaticTextPrivate::QStaticTextPrivate(const QStaticTextPrivate &other)
    : text(other.text), font(other.font), textWidth(other.textWidth), matrix(other.matrix),
      items(nullptr), itemCount(0), glyphPool(nullptr), positionPool(nullptr), textOption(other.textOption),
      needsRelayout(true), useBackendOptimizations(other.useBackendOptimizations),
      textFormat(other.textFormat), untransformedCoordinates(other.untransformedCoordinates)
{
}

//  from src/gui/text/qstatictext.cpp, line 384, as _ZN18QStaticTextPrivateD1Ev
inline QStaticTextPrivate::~QStaticTextPrivate()
{
    delete[] items;
    delete[] glyphPool;
    delete[] positionPool;
}

//  from src/gui/text/qstatictext.cpp, line 567, as _ZN18QStaticTextPrivate9paintTextERK7QPointFP8QPainterRK6QColor
inline void QStaticTextPrivate::paintText(const QPointF &topLeftPosition, QPainter *p, const QColor &pen)
{
    bool preferRichText = textFormat == Qt::RichText
                          || (textFormat == Qt::AutoText && Qt::mightBeRichText(text));

    if (!preferRichText) {
        QTextLayout textLayout;
        textLayout.setText(text);
        textLayout.setFont(font);
        textLayout.setTextOption(textOption);
        textLayout.setCacheEnabled(true);

        qreal height = 0;
        textLayout.beginLayout();
        while (1) {
            QTextLine line = textLayout.createLine();
            if (!line.isValid())
                break;
            line.setLeadingIncluded(true);

            if (textWidth >= 0.0)
                line.setLineWidth(textWidth);
            else
                line.setLineWidth(QFIXED_MAX);
            line.setPosition(QPointF(0.0, height));
            height += line.height();
            if (line.leading() < 0)
                height += qCeil(line.leading());
        }
        textLayout.endLayout();

        actualSize = textLayout.boundingRect().size();
        p->setPen(pen);
        textLayout.draw(p, topLeftPosition);
    } else {
        QTextDocument document;
#ifndef QT_NO_CSSPARSER
        document.setDefaultStyleSheet(QString::fromLatin1("body { color: rgba(%1, %2, %3, %4%) }")
                                      .arg(QString::number(pen.red()))
                                      .arg(QString::number(pen.green()))
                                      .arg(QString::number(pen.blue()))
                                      .arg(QString::number(pen.alpha())));
#endif
        document.setDefaultFont(font);
        document.setDocumentMargin(0.0);
#ifndef QT_NO_TEXTHTMLPARSER
        document.setHtml(text);
#else
        document.setPlainText(text);
#endif
        if (textWidth >= 0.0)
            document.setTextWidth(textWidth);
        else
            document.adjustSize();
        document.setDefaultTextOption(textOption);

        p->save();
        p->translate(topLeftPosition);
        QAbstractTextDocumentLayout::PaintContext ctx;
        ctx.palette.setColor(QPalette::Text, pen);
        document.documentLayout()->draw(p, ctx);
        p->restore();

        actualSize = document.size();
    }
}

//  from src/gui/text/qstatictext.cpp, line 391, as _ZN18QStaticTextPrivate3getEPK11QStaticText
inline QStaticTextPrivate *QStaticTextPrivate::get(const QStaticText *q)
{
    return q->data.data();
}

//  from src/gui/text/qstatictext.cpp, line 491, as local:qstatictext.cpp:DrawTextItemDevice
namespace {
class DrawTextItemDevice: public QPaintDevice
    {
    public:
        DrawTextItemDevice(bool untransformedCoordinates, bool useBackendOptimizations)
        {
            m_paintEngine = new DrawTextItemRecorder(untransformedCoordinates,
                                                     useBackendOptimizations);
        }

        ~DrawTextItemDevice()
        {
            delete m_paintEngine;
        }

        int metric(PaintDeviceMetric m) const override
        {
            int val;
            switch (m) {
            case PdmWidth:
            case PdmHeight:
            case PdmWidthMM:
            case PdmHeightMM:
                val = 0;
                break;
            case PdmDpiX:
            case PdmPhysicalDpiX:
                val = qt_defaultDpiX();
                break;
            case PdmDpiY:
            case PdmPhysicalDpiY:
                val = qt_defaultDpiY();
                break;
            case PdmNumColors:
                val = 16777216;
                break;
            case PdmDepth:
                val = 24;
                break;
            case PdmDevicePixelRatio:
                val = 1;
                break;
            case PdmDevicePixelRatioScaled:
                val = devicePixelRatioFScale();
                break;
            default:
                val = 0;
                qWarning("DrawTextItemDevice::metric: Invalid metric command");
            }
            return val;
        }

        virtual QPaintEngine *paintEngine() const override
        {
            return m_paintEngine;
        }

        QList<glyph_t> glyphs() const
        {
            return m_paintEngine->glyphs();
        }

        QList<QFixedPoint> positions() const
        {
            return m_paintEngine->positions();
        }

        QList<QStaticTextItem> items() const
        {
            return m_paintEngine->items();
        }

    private:
        DrawTextItemRecorder *m_paintEngine;
    };
}  // namespace

//  from src/gui/text/qstatictext.cpp, line 634, as _ZN18QStaticTextPrivate4initEv
inline void QStaticTextPrivate::init()
{
    delete[] items;
    delete[] glyphPool;
    delete[] positionPool;

    position = QPointF(0, 0);

    DrawTextItemDevice device(untransformedCoordinates, useBackendOptimizations);
    {
        QPainter painter(&device);
        painter.setFont(font);
        painter.setTransform(matrix);

        paintText(QPointF(0, 0), &painter, QColor(0, 0, 0, 0));
    }

    QList<QStaticTextItem> deviceItems = device.items();
    QList<QFixedPoint> positions = device.positions();
    QList<glyph_t> glyphs = device.glyphs();

    itemCount = deviceItems.size();
    items = new QStaticTextItem[itemCount];

    glyphPool = new glyph_t[glyphs.size()];
    memcpy(glyphPool, glyphs.constData(), glyphs.size() * sizeof(glyph_t));

    positionPool = new QFixedPoint[positions.size()];
    memcpy(positionPool, positions.constData(), positions.size() * sizeof(QFixedPoint));

    for (int i=0; i<itemCount; ++i) {
        items[i] = deviceItems.at(i);

        items[i].glyphs = glyphPool + items[i].glyphOffset;
        items[i].glyphPositions = positionPool + items[i].positionOffset;
    }

    needsRelayout = false;
}
//  -----------------------------------------------------------------------

//  QStaticTextPrivate::QStaticTextPrivate()
extern "C" Q_DECL_EXPORT
QStaticTextPrivate *ritual_ZN18QStaticTextPrivateC1Ev() {
  return new QStaticTextPrivate();
}

//  QStaticTextPrivate::QStaticTextPrivate(const QStaticTextPrivate &other)
extern "C" Q_DECL_EXPORT
QStaticTextPrivate *ritual_ZN18QStaticTextPrivateC1ERKS_(
    const QStaticTextPrivate *other) {
  return new QStaticTextPrivate(*other);
}

//  QStaticTextPrivate::~QStaticTextPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStaticTextPrivateD1Ev(QStaticTextPrivate *self) {
  delete self;
}

//  void QStaticTextPrivate::paintText(const QPointF &pos, QPainter *p, const
//      QColor &pen)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStaticTextPrivate9paintTextERK7QPointFP8QPainterRK6QColor(
    QStaticTextPrivate *self,
    const QPointF *pos,
    QPainter *p,
    const QColor *pen) {
  self->paintText(*pos, p, *pen);
}

//  void QStaticTextPrivate::invalidate()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStaticTextPrivate10invalidateEv(QStaticTextPrivate *self) {
  self->invalidate();
}

//  QStaticTextPrivate *QStaticTextPrivate::get(const QStaticText *q)
extern "C" Q_DECL_EXPORT
QStaticTextPrivate *ritual_ZN18QStaticTextPrivate3getEPK11QStaticText(
    const QStaticText *q) {
  return QStaticTextPrivate::get(q);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qatomic.h>
#include <QtCore/qstring.h>
#include <QtGui/qfont.h>
#include <QtCore/qsize.h>
#include <QtGui/qtransform.h>
#include <QtGui/qtextoption.h>

//  reads the data member QAtomicInt QStaticTextPrivate::ref
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_18QStaticTextPrivate3ref(QStaticTextPrivate *self) {
  return &self->ref;
}

//  writes the data member QAtomicInt QStaticTextPrivate::ref
extern "C" Q_DECL_EXPORT
void ritual_set_18QStaticTextPrivate3ref(
    QStaticTextPrivate *self,
    const QAtomicInt *value) {
  self->ref = *value;
}

//  reads the data member QString QStaticTextPrivate::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QStaticTextPrivate4text(QStaticTextPrivate *self) {
  return new QString(self->text);
}

//  writes the data member QString QStaticTextPrivate::text
extern "C" Q_DECL_EXPORT
void ritual_set_18QStaticTextPrivate4text(
    QStaticTextPrivate *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member QFont QStaticTextPrivate::font
extern "C" Q_DECL_EXPORT
QFont *ritual_get_18QStaticTextPrivate4font(QStaticTextPrivate *self) {
  return &self->font;
}

//  writes the data member QFont QStaticTextPrivate::font
extern "C" Q_DECL_EXPORT
void ritual_set_18QStaticTextPrivate4font(
    QStaticTextPrivate *self,
    const QFont *value) {
  self->font = *value;
}

//  reads the data member qreal QStaticTextPrivate::textWidth
extern "C" Q_DECL_EXPORT
qreal ritual_get_18QStaticTextPrivate9textWidth(QStaticTextPrivate *self) {
  return self->textWidth;
}

//  writes the data member qreal QStaticTextPrivate::textWidth
extern "C" Q_DECL_EXPORT
void ritual_set_18QStaticTextPrivate9textWidth(
    QStaticTextPrivate *self,
    qreal value) {
  self->textWidth = value;
}

//  reads the data member QSizeF QStaticTextPrivate::actualSize
extern "C" Q_DECL_EXPORT
QSizeF *ritual_get_18QStaticTextPrivate10actualSize(
    QStaticTextPrivate *self) {
  return &self->actualSize;
}

//  writes the data member QSizeF QStaticTextPrivate::actualSize
extern "C" Q_DECL_EXPORT
void ritual_set_18QStaticTextPrivate10actualSize(
    QStaticTextPrivate *self,
    const QSizeF *value) {
  self->actualSize = *value;
}

//  reads the data member QPointF QStaticTextPrivate::position
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_18QStaticTextPrivate8position(QStaticTextPrivate *self) {
  return &self->position;
}

//  writes the data member QPointF QStaticTextPrivate::position
extern "C" Q_DECL_EXPORT
void ritual_set_18QStaticTextPrivate8position(
    QStaticTextPrivate *self,
    const QPointF *value) {
  self->position = *value;
}

//  reads the data member QTransform QStaticTextPrivate::matrix
extern "C" Q_DECL_EXPORT
QTransform *ritual_get_18QStaticTextPrivate6matrix(
    QStaticTextPrivate *self) {
  return &self->matrix;
}

//  writes the data member QTransform QStaticTextPrivate::matrix
extern "C" Q_DECL_EXPORT
void ritual_set_18QStaticTextPrivate6matrix(
    QStaticTextPrivate *self,
    const QTransform *value) {
  self->matrix = *value;
}

//  reads the data member QStaticTextItem * QStaticTextPrivate::items
extern "C" Q_DECL_EXPORT
QStaticTextItem *ritual_get_18QStaticTextPrivate5items(
    QStaticTextPrivate *self) {
  return self->items;
}

//  writes the data member QStaticTextItem * QStaticTextPrivate::items
extern "C" Q_DECL_EXPORT
void ritual_set_18QStaticTextPrivate5items(
    QStaticTextPrivate *self,
    QStaticTextItem *value) {
  self->items = value;
}

//  reads the data member int QStaticTextPrivate::itemCount
extern "C" Q_DECL_EXPORT
int ritual_get_18QStaticTextPrivate9itemCount(QStaticTextPrivate *self) {
  return self->itemCount;
}

//  writes the data member int QStaticTextPrivate::itemCount
extern "C" Q_DECL_EXPORT
void ritual_set_18QStaticTextPrivate9itemCount(
    QStaticTextPrivate *self,
    int value) {
  self->itemCount = value;
}

//  reads the data member QFixedPoint * QStaticTextPrivate::positionPool
extern "C" Q_DECL_EXPORT
QFixedPoint *ritual_get_18QStaticTextPrivate12positionPool(
    QStaticTextPrivate *self) {
  return self->positionPool;
}

//  writes the data member QFixedPoint * QStaticTextPrivate::positionPool
extern "C" Q_DECL_EXPORT
void ritual_set_18QStaticTextPrivate12positionPool(
    QStaticTextPrivate *self,
    QFixedPoint *value) {
  self->positionPool = value;
}

//  reads the data member QTextOption QStaticTextPrivate::textOption
extern "C" Q_DECL_EXPORT
QTextOption *ritual_get_18QStaticTextPrivate10textOption(
    QStaticTextPrivate *self) {
  return &self->textOption;
}

//  writes the data member QTextOption QStaticTextPrivate::textOption
extern "C" Q_DECL_EXPORT
void ritual_set_18QStaticTextPrivate10textOption(
    QStaticTextPrivate *self,
    const QTextOption *value) {
  self->textOption = *value;
}

//  reads the data member unsigned char QStaticTextPrivate::needsRelayout
extern "C" Q_DECL_EXPORT
unsigned char ritual_get_18QStaticTextPrivate13needsRelayout(
    QStaticTextPrivate *self) {
  return self->needsRelayout;
}

//  writes the data member unsigned char QStaticTextPrivate::needsRelayout
extern "C" Q_DECL_EXPORT
void ritual_set_18QStaticTextPrivate13needsRelayout(
    QStaticTextPrivate *self,
    unsigned char value) {
  self->needsRelayout = value;
}

//  reads the data member unsigned char
//      QStaticTextPrivate::useBackendOptimizations
extern "C" Q_DECL_EXPORT
unsigned char ritual_get_18QStaticTextPrivate23useBackendOptimizations(
    QStaticTextPrivate *self) {
  return self->useBackendOptimizations;
}

//  writes the data member unsigned char
//      QStaticTextPrivate::useBackendOptimizations
extern "C" Q_DECL_EXPORT
void ritual_set_18QStaticTextPrivate23useBackendOptimizations(
    QStaticTextPrivate *self,
    unsigned char value) {
  self->useBackendOptimizations = value;
}

//  reads the data member unsigned char QStaticTextPrivate::textFormat
extern "C" Q_DECL_EXPORT
unsigned char ritual_get_18QStaticTextPrivate10textFormat(
    QStaticTextPrivate *self) {
  return self->textFormat;
}

//  writes the data member unsigned char QStaticTextPrivate::textFormat
extern "C" Q_DECL_EXPORT
void ritual_set_18QStaticTextPrivate10textFormat(
    QStaticTextPrivate *self,
    unsigned char value) {
  self->textFormat = value;
}

//  reads the data member unsigned char
//      QStaticTextPrivate::untransformedCoordinates
extern "C" Q_DECL_EXPORT
unsigned char ritual_get_18QStaticTextPrivate24untransformedCoordinates(
    QStaticTextPrivate *self) {
  return self->untransformedCoordinates;
}

//  writes the data member unsigned char
//      QStaticTextPrivate::untransformedCoordinates
extern "C" Q_DECL_EXPORT
void ritual_set_18QStaticTextPrivate24untransformedCoordinates(
    QStaticTextPrivate *self,
    unsigned char value) {
  self->untransformedCoordinates = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QStaticTextPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QStaticTextPrivate4initEv(QStaticTextPrivate *self) {
  self->init();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QStaticTextPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QStaticTextPrivate() {
  return new QMetaType(QMetaType::fromType<QStaticTextPrivate>());
}
