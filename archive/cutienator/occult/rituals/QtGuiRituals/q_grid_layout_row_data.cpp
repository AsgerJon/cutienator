//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qgridlayoutengine_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qgridlayoutengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qglobal.h>
#include <QtGui/private/qgridlayoutengine_p.h>
#include <QtCore/qvarlengtharray.h>
#include <QtCore/QtDebug>
#include <QtCore/qmath.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/gui/util/qgridlayoutengine.cpp, line 17, as local:qgridlayoutengine.cpp:LAYOUTITEMSIZE_MAX
#define LAYOUTITEMSIZE_MAX (1 << 24)

//  from src/gui/util/qgridlayoutengine.cpp, line 32, as local:qgridlayoutengine.cpp:growthFactorBelowPreferredSize
static qreal growthFactorBelowPreferredSize(qreal desired, qreal sumAvailable, qreal sumDesired)
{
    Q_ASSERT(sumDesired != 0.0);
    return desired * qPow(sumAvailable / sumDesired, desired / sumDesired);
}

//  from src/gui/util/qgridlayoutengine.cpp, line 51, as local:qgridlayoutengine.cpp:compare
static qreal compare(const QGridLayoutBox &box1, const QGridLayoutBox &box2, int which)
{
    qreal size1 = box1.q_sizes(which);
    qreal size2 = box2.q_sizes(which);

    if (which == MaximumSize) {
        return size2 - size1;
    } else {
        return size1 - size2;
    }
}

//  from src/gui/util/qgridlayoutengine.cpp, line 167, as local:qgridlayoutengine.cpp:qround
namespace {
static inline qreal qround(qreal f)
{
    return std::floor(f + qreal(0.5));
}
}  // namespace

//  from src/gui/util/qgridlayoutengine.cpp, line 120, as _ZN18QGridLayoutRowData5resetEi
inline void QGridLayoutRowData::reset(int count)
{
    ignore.fill(false, count);
    boxes.fill(QGridLayoutBox(), count);
    multiCellMap.clear();
    stretches.fill(0, count);
    spacings.fill(0.0, count);
    hasIgnoreFlag = false;
}

//  from src/gui/util/qgridlayoutengine.cpp, line 420, as _ZNK18QGridLayoutRowData8totalBoxEii
inline QGridLayoutBox QGridLayoutRowData::totalBox(int start, int end) const
{
    QGridLayoutBox result;
    if (start < end) {
        result.q_maximumSize = 0.0;
        qreal nextSpacing = 0.0;
        for (int i = start; i < end; ++i) {
            if (ignore.testBit(i))
                continue;
            result.add(boxes.at(i), stretches.at(i), nextSpacing);
            nextSpacing = spacings.at(i);
        }
    }
    return result;
}

//  from src/gui/util/qgridlayoutengine.cpp, line 436, as _ZN18QGridLayoutRowData8stealBoxEiiiPdS0_
inline void QGridLayoutRowData::stealBox(int start, int end, int which, qreal *positions, qreal *sizes)
{
    qreal offset = 0.0;
    qreal nextSpacing = 0.0;

    for (int i = start; i < end; ++i) {
        qreal avail = 0.0;

        if (!ignore.testBit(i)) {
            const QGridLayoutBox &box = boxes.at(i);
            avail = box.q_sizes(which);
            offset += nextSpacing;
            nextSpacing = spacings.at(i);
        }

        *positions++ = offset;
        *sizes++ = avail;
        offset += avail;
    }
}

//  from src/gui/util/qgridlayoutengine.cpp, line 38, as local:qgridlayoutengine.cpp:fixedDescent
static qreal fixedDescent(qreal descent, qreal ascent, qreal targetSize)
{
    if (descent < 0.0)
        return -1.0;

    Q_ASSERT(descent >= 0.0);
    Q_ASSERT(ascent >= 0.0);
    Q_ASSERT(targetSize >= ascent + descent);

    qreal extra = targetSize - (ascent + descent);
    return descent + (extra / 2.0);
}

//  from src/gui/util/qgridlayoutengine.cpp, line 130, as _ZN18QGridLayoutRowData20distributeMultiCellsERK18QGridLayoutRowInfob
inline void QGridLayoutRowData::distributeMultiCells(const QGridLayoutRowInfo &rowInfo, bool snapToPixelGrid)
{
    MultiCellMap::const_iterator i = multiCellMap.constBegin();
    for (; i != multiCellMap.constEnd(); ++i) {
        int start = i.key().first;
        int span = i.key().second;
        int end = start + span;
        const QGridLayoutBox &box = i.value().q_box;
        int stretch = i.value().q_stretch;

        QGridLayoutBox totalBox = this->totalBox(start, end);
        QVarLengthArray<QGridLayoutBox> extras(span);
        QVarLengthArray<qreal> dummy(span);
        QVarLengthArray<qreal> newSizes(span);

        for (int j = 0; j < NSizes; ++j) {
            qreal extra = compare(box, totalBox, j);
            if (extra > 0.0) {
                calculateGeometries(start, end, box.q_sizes(j), dummy.data(), newSizes.data(),
                                    nullptr, totalBox, rowInfo, snapToPixelGrid);

                for (int k = 0; k < span; ++k)
                    extras[k].q_sizes(j) = newSizes[k];
            }
        }

        for (int k = 0; k < span; ++k) {
            boxes[start + k].combine(extras[k]);
            if (stretch != 0)
                stretches[start + k] = qMax(stretches[start + k], stretch);
        }
    }
    multiCellMap.clear();
}

//  from src/gui/util/qgridlayoutengine.cpp, line 173, as _ZN18QGridLayoutRowData19calculateGeometriesEiidPdS0_S0_RK14QGridLayoutBoxRK18QGridLayoutRowInfob
inline void QGridLayoutRowData::calculateGeometries(int start, int end, qreal targetSize, qreal *positions,
                                             qreal *sizes, qreal *descents,
                                             const QGridLayoutBox &totalBox,
                                             const QGridLayoutRowInfo &rowInfo, bool snapToPixelGrid)
{
    Q_ASSERT(end > start);

    targetSize = qMax(totalBox.q_minimumSize, targetSize);

    int n = end - start;
    QVarLengthArray<qreal> newSizes(n);
    QVarLengthArray<qreal> factors(n);
    qreal sumFactors = 0.0;
    int sumStretches = 0;
    qreal sumAvailable;

    for (int i = 0; i < n; ++i) {
        const int stretch = stretches.at(start + i);
        if (stretch > 0)
            sumStretches += stretch;
    }

    if (targetSize < totalBox.q_preferredSize) {
        stealBox(start, end, MinimumSize, positions, sizes);

        sumAvailable = targetSize - totalBox.q_minimumSize;
        if (sumAvailable > 0.0) {
            const qreal totalBox_preferredSize = qMin(totalBox.q_preferredSize, qreal(LAYOUTITEMSIZE_MAX));
            qreal sumDesired = totalBox_preferredSize - totalBox.q_minimumSize;

            for (int i = 0; i < n; ++i) {
                if (ignore.testBit(start + i)) {
                    factors[i] = 0.0;
                    continue;
                }

                const QGridLayoutBox &box = boxes.at(start + i);
                const qreal box_preferredSize = qMin(box.q_preferredSize, qreal(LAYOUTITEMSIZE_MAX));
                qreal desired = box_preferredSize - box.q_minimumSize;
                factors[i] = growthFactorBelowPreferredSize(desired, sumAvailable, sumDesired);
                sumFactors += factors[i];
            }

            for (int i = 0; i < n; ++i) {
                Q_ASSERT(sumFactors > 0.0);
                qreal delta = sumAvailable * factors[i] / sumFactors;
                newSizes[i] = sizes[i] + delta;
            }
        }
    } else {
        bool isLargerThanMaximum = (targetSize > totalBox.q_maximumSize);
        if (isLargerThanMaximum) {
            stealBox(start, end, MaximumSize, positions, sizes);
            sumAvailable = targetSize - totalBox.q_maximumSize;
        } else {
            stealBox(start, end, PreferredSize, positions, sizes);
            sumAvailable = targetSize - totalBox.q_preferredSize;
        }

        if (sumAvailable > 0.0) {
            qreal sumCurrentAvailable = sumAvailable;
            bool somethingHasAMaximumSize = false;

            qreal sumSizes = 0.0;
            for (int i = 0; i < n; ++i)
                sumSizes += sizes[i];

            for (int i = 0; i < n; ++i) {
                if (ignore.testBit(start + i)) {
                    newSizes[i] = 0.0;
                    factors[i] = 0.0;
                    continue;
                }

                const QGridLayoutBox &box = boxes.at(start + i);
                qreal boxSize;

                qreal desired;
                if (isLargerThanMaximum) {
                    boxSize = box.q_maximumSize;
                    desired = rowInfo.boxes.value(start + i).q_maximumSize - boxSize;
                } else {
                    boxSize = box.q_preferredSize;
                    desired = box.q_maximumSize - boxSize;
                }
                if (desired == 0.0) {
                    newSizes[i] = sizes[i];
                    factors[i] = 0.0;
                } else {
                    Q_ASSERT(desired > 0.0);

                    int stretch = stretches[start + i];
                    if (sumStretches == 0) {
                        if (hasIgnoreFlag || sizes[i] == 0.0) {
                            factors[i] = (stretch < 0) ? 1.0 : 0.0;
                        } else {
                            factors[i] = (stretch < 0) ? sizes[i] : 0.0;
                        }
                    } else if (stretch == sumStretches) {
                        factors[i] = 1.0;
                    } else if (stretch <= 0) {
                        factors[i] = 0.0;
                    } else {
                        qreal ultimateSize;
                        qreal ultimateSumSizes;
                        qreal x = ((stretch * sumSizes)
                                   - (sumStretches * boxSize))
                                  / (sumStretches - stretch);
                        if (x >= 0.0) {
                            ultimateSize = boxSize + x;
                            ultimateSumSizes = sumSizes + x;
                        } else {
                            ultimateSize = boxSize;
                            ultimateSumSizes = (sumStretches * boxSize)
                                                        / stretch;
                        }

                        /*
                            We multiply these by 1.5 to give some space for a smooth transition
                            (at the expense of the stretch factors, which are not fully respected
                            during the transition).
                        */
                        ultimateSize = ultimateSize * 3 / 2;
                        ultimateSumSizes = ultimateSumSizes * 3 / 2;

                        qreal beta = ultimateSumSizes - sumSizes;
                        if (qFuzzyIsNull(beta)) {
                            factors[i] = 1;
                        } else {
                            qreal alpha = qMin(sumCurrentAvailable, beta);
                            qreal ultimateFactor = (stretch * ultimateSumSizes / sumStretches)
                                                   - (boxSize);
                            qreal transitionalFactor = sumCurrentAvailable * (ultimateSize - boxSize) / beta;

                            factors[i] = ((alpha * ultimateFactor)
                                          + ((beta - alpha) * transitionalFactor)) / beta;
                        }

                    }
                    sumFactors += factors[i];
                    if (desired < sumCurrentAvailable)
                        somethingHasAMaximumSize = true;

                    newSizes[i] = -1.0;
                }
            }

            bool keepGoing = somethingHasAMaximumSize;
            while (keepGoing) {
                //sumCurrentAvailable is so large that something *might* reach its maximum size
                keepGoing = false;

                for (int i = 0; i < n; ++i) {
                    if (newSizes[i] >= 0.0)
                        continue;

                    const QList<QGridLayoutBox> &rBoxes = isLargerThanMaximum ? rowInfo.boxes : boxes;
                    const QGridLayoutBox &box = rBoxes.value(start + i);
                    qreal maxBoxSize = box.q_maximumSize;

                    if (snapToPixelGrid)
                        maxBoxSize = qMax(box.q_minimumSize, std::floor(maxBoxSize));

                    qreal avail = sumCurrentAvailable * factors[i] / sumFactors;
                    if (sizes[i] + avail >= maxBoxSize) {
                        newSizes[i] = maxBoxSize;
                        sumCurrentAvailable -= maxBoxSize - sizes[i];
                        sumFactors -= factors[i];
                        keepGoing = (sumCurrentAvailable > 0.0);
                        if (!keepGoing)
                            break;
                    }
                }
            }
            for (int i = 0; i < n; ++i) {
                if (newSizes[i] < 0.0) {
                    qreal delta = (sumFactors == 0.0) ? 0.0
                                                      : sumCurrentAvailable * factors[i] / sumFactors;
                    newSizes[i] = sizes[i] + delta;
                }
            }
        }
    }

    if (sumAvailable > 0) {
        qreal offset = 0;
        for (int i = 0; i < n; ++i) {
            qreal delta = newSizes[i] - sizes[i];
            positions[i] += offset;
            sizes[i] += delta;
            offset += delta;
        }

#if 0 // some "pixel allocation"
        int surplus = targetSize - (positions[n - 1] + sizes[n - 1]);
        Q_ASSERT(surplus >= 0 && surplus <= n);

        int prevSurplus = -1;
        while (surplus > 0 && surplus != prevSurplus) {
            prevSurplus = surplus;

            int offset = 0;
            for (int i = 0; i < n; ++i) {
                const QGridLayoutBox &box = boxes.at(start + i);
                int delta = (!ignore.testBit(start + i) && surplus > 0
                             && factors[i] > 0 && sizes[i] < box.q_maximumSize)
                    ? 1 : 0;

                positions[i] += offset;
                sizes[i] += delta;
                offset += delta;
                surplus -= delta;
            }
        }
        Q_ASSERT(surplus == 0);
#endif
    }
    if (snapToPixelGrid) {
        for (int i = 0; i < n; ++i) {
            const qreal oldpos = positions[i];
            positions[i] = qround(oldpos);
            const qreal delta = positions[i] - oldpos;
            sizes[i] -= delta;
            if (i > 0)
                sizes[i - 1] += delta;
        }

        sizes[n - 1] = targetSize - positions[n - 1];
        // This loop serves two purposes:
        // 1. round off the small epsilons produced by the above loop.
        // 2. avoid that the above loop didn't make the cell width smaller than its minimum constraint.
        for (int i = 0; i < n; ++i) {
            const QGridLayoutBox &box = boxes.at(start + i);
            sizes[i] = qMax(box.q_minimumSize, qround(sizes[i]));
        }
    }

    if (descents) {
        for (int i = 0; i < n; ++i) {
            if (ignore.testBit(start + i))
                continue;
            const QGridLayoutBox &box = boxes.at(start + i);
            descents[i] = fixedDescent(box.q_minimumDescent, box.q_minimumAscent, sizes[i]);
        }
    }
}
//  -----------------------------------------------------------------------

//  void QGridLayoutRowData::reset(int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGridLayoutRowData5resetEi(
    QGridLayoutRowData *self,
    int count) {
  self->reset(count);
}

//  QGridLayoutBox QGridLayoutRowData::totalBox(int start, int end) const
extern "C" Q_DECL_EXPORT
QGridLayoutBox *ritual_ZNK18QGridLayoutRowData8totalBoxEii(
    const QGridLayoutRowData *self,
    int start,
    int end) {
  return new QGridLayoutBox(self->totalBox(start, end));
}

//  void QGridLayoutRowData::stealBox(int start, int end, int which, qreal
//      *positions, qreal *sizes)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGridLayoutRowData8stealBoxEiiiPdS0_(
    QGridLayoutRowData *self,
    int start,
    int end,
    int which,
    qreal *positions,
    qreal *sizes) {
  self->stealBox(start, end, which, positions, sizes);
}

//  QGridLayoutRowData::~QGridLayoutRowData()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGridLayoutRowDataD1Ev(QGridLayoutRowData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbitarray.h>
#include <QtCore/qlist.h>

//  QGridLayoutRowData::QGridLayoutRowData()
extern "C" Q_DECL_EXPORT
QGridLayoutRowData *ritual_ZN18QGridLayoutRowDataC1Ev() {
  return new QGridLayoutRowData();
}

//  QGridLayoutRowData::QGridLayoutRowData(const QGridLayoutRowData &other)
extern "C" Q_DECL_EXPORT
QGridLayoutRowData *ritual_ZN18QGridLayoutRowDataC1ERKS_(
    const QGridLayoutRowData *other) {
  return new QGridLayoutRowData(*other);
}

//  reads the data member QBitArray QGridLayoutRowData::ignore
extern "C" Q_DECL_EXPORT
QBitArray *ritual_get_18QGridLayoutRowData6ignore(QGridLayoutRowData *self) {
  return &self->ignore;
}

//  writes the data member QBitArray QGridLayoutRowData::ignore
extern "C" Q_DECL_EXPORT
void ritual_set_18QGridLayoutRowData6ignore(
    QGridLayoutRowData *self,
    const QBitArray *value) {
  self->ignore = *value;
}

//  reads the data member QList<QGridLayoutBox> QGridLayoutRowData::boxes
extern "C" Q_DECL_EXPORT
QList<QGridLayoutBox> *ritual_get_18QGridLayoutRowData5boxes(
    QGridLayoutRowData *self) {
  return &self->boxes;
}

//  writes the data member QList<QGridLayoutBox> QGridLayoutRowData::boxes
extern "C" Q_DECL_EXPORT
void ritual_set_18QGridLayoutRowData5boxes(
    QGridLayoutRowData *self,
    const QList<QGridLayoutBox> *value) {
  self->boxes = *value;
}

//  reads the data member QList<int> QGridLayoutRowData::stretches
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_18QGridLayoutRowData9stretches(
    QGridLayoutRowData *self) {
  return &self->stretches;
}

//  writes the data member QList<int> QGridLayoutRowData::stretches
extern "C" Q_DECL_EXPORT
void ritual_set_18QGridLayoutRowData9stretches(
    QGridLayoutRowData *self,
    const QList<int> *value) {
  self->stretches = *value;
}

//  reads the data member QList<qreal> QGridLayoutRowData::spacings
extern "C" Q_DECL_EXPORT
QList<double> *ritual_get_18QGridLayoutRowData8spacings(
    QGridLayoutRowData *self) {
  return &self->spacings;
}

//  writes the data member QList<qreal> QGridLayoutRowData::spacings
extern "C" Q_DECL_EXPORT
void ritual_set_18QGridLayoutRowData8spacings(
    QGridLayoutRowData *self,
    const QList<double> *value) {
  self->spacings = *value;
}

//  reads the data member bool QGridLayoutRowData::hasIgnoreFlag
extern "C" Q_DECL_EXPORT
bool ritual_get_18QGridLayoutRowData13hasIgnoreFlag(
    QGridLayoutRowData *self) {
  return self->hasIgnoreFlag;
}

//  writes the data member bool QGridLayoutRowData::hasIgnoreFlag
extern "C" Q_DECL_EXPORT
void ritual_set_18QGridLayoutRowData13hasIgnoreFlag(
    QGridLayoutRowData *self,
    bool value) {
  self->hasIgnoreFlag = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QGridLayoutRowData::distributeMultiCells(const QGridLayoutRowInfo
//      &rowInfo, bool snapToPixelGrid)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGridLayoutRowData20distributeMultiCellsERK18QGridLayoutRowInfob(
    QGridLayoutRowData *self,
    const QGridLayoutRowInfo *rowInfo,
    bool snapToPixelGrid) {
  self->distributeMultiCells(*rowInfo, snapToPixelGrid);
}

//  void QGridLayoutRowData::calculateGeometries(int start, int end, qreal
//      targetSize, qreal *positions, qreal *sizes, qreal *descents, const
//      QGridLayoutBox &totalBox, const QGridLayoutRowInfo &rowInfo, bool
//      snapToPixelGrid)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QGridLayoutRowData19calculateGeometriesEiidPdS0_S0_RK14QGridLayoutBoxRK18QGridLayoutRowInfob(
    QGridLayoutRowData *self,
    int start,
    int end,
    qreal targetSize,
    qreal *positions,
    qreal *sizes,
    qreal *descents,
    const QGridLayoutBox *totalBox,
    const QGridLayoutRowInfo *rowInfo,
    bool snapToPixelGrid) {
  self->calculateGeometries(
      start,
      end,
      targetSize,
      positions,
      sizes,
      descents,
      *totalBox,
      *rowInfo,
      snapToPixelGrid);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGridLayoutRowData, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGridLayoutRowData() {
  return new QMetaType(QMetaType::fromType<QGridLayoutRowData>());
}
